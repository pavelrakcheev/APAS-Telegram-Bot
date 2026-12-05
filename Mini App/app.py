from functools import wraps
from hashlib import sha256
import hmac
import json
import os
from pathlib import Path
import re
import sys
import time
from urllib.parse import parse_qsl

from dotenv import load_dotenv
from flask import Flask, abort, jsonify, request, send_from_directory

APP_ROOT = Path(__file__).resolve().parent
load_dotenv()

sys.path.append(str(APP_ROOT.parent / 'Modules'))

try:
    from arc_weather import get_weather_info
    WEATHER_MODULE_AVAILABLE = True
except ImportError:
    WEATHER_MODULE_AVAILABLE = False

app = Flask(__name__, static_folder=None)
app.config['MAX_CONTENT_LENGTH'] = 4096

INIT_DATA_KEY_ENV = 'APAS_TELEGRAM_INIT_DATA_KEY'
INIT_DATA_MAX_AGE = 3600
INIT_DATA_FUTURE_SKEW = 30
SETTINGS = frozenset({
    'streaming_enabled', 'updates_enabled', 'changes_enabled', 'promo_enabled'
})

POSSIBLE_PATHS = (
    APP_ROOT / 'users_data.json',
    APP_ROOT.parent / 'users_data.json',
    APP_ROOT.parent / 'data' / 'users_data.json',
    Path('/data/users_data.json'),
    Path('/opt/render/project/src/users_data.json'),
    Path.cwd() / 'users_data.json',
)
USERS_DATA_FILE = next((path for path in POSSIBLE_PATHS if path.is_file()), POSSIBLE_PATHS[0])


def validate_init_data(raw, key, *, now):
    """Return the user ID from a fresh Telegram-signed Mini App session."""
    if not raw or len(raw) > 8192:
        return None
    try:
        pairs = parse_qsl(raw, keep_blank_values=True, strict_parsing=True,
                          errors='strict', max_num_fields=40)
        fields = dict(pairs)
        if len(pairs) != len(fields):
            return None
        received_hash = fields.pop('hash')
        if not re.fullmatch(r'[0-9a-f]{64}', received_hash):
            return None
        if any(not re.fullmatch(r'[a-z][a-z0-9_]{0,40}', k) or '\n' in v or '\r' in v
               for k, v in fields.items()):
            return None
        check_string = '\n'.join(f'{name}={value}' for name, value in sorted(fields.items()))
        expected_hash = hmac.new(key, check_string.encode('utf-8'), sha256).hexdigest()
        if not hmac.compare_digest(received_hash, expected_hash):
            return None
        raw_date = fields['auth_date']
        if not re.fullmatch(r'[0-9]{1,12}', raw_date):
            return None
        age = now - int(raw_date)
        if not -INIT_DATA_FUTURE_SKEW <= age <= INIT_DATA_MAX_AGE:
            return None
        user = json.loads(fields['user'])
        user_id = user.get('id') if isinstance(user, dict) else None
        if type(user_id) is not int or not 0 < user_id < 2 ** 52:
            return None
        return str(user_id)
    except (KeyError, ValueError):
        return None


def require_telegram_identity(view):
    @wraps(view)
    def protected():
        key_hex = os.environ.get(INIT_DATA_KEY_ENV, '')
        if not re.fullmatch(r'[0-9a-fA-F]{64}', key_hex):
            return jsonify({'error': 'Mini App authentication unavailable'}), 503
        user_id = validate_init_data(
            request.headers.get('X-Telegram-Init-Data', ''), bytes.fromhex(key_hex),
            now=time.time(),
        )
        if user_id is None:
            return jsonify({'error': 'Open this Mini App from Telegram again'}), 401
        return view(user_id)
    return protected


@app.after_request
def prevent_private_caching(response):
    if request.endpoint in {'get_user_profile', 'get_user_settings', 'update_user_settings'}:
        response.headers['Cache-Control'] = 'no-store'
    return response


def load_profile_store():
    with Path(USERS_DATA_FILE).open(encoding='utf-8') as fp:
        data = json.load(fp)
    if not isinstance(data, dict):
        raise ValueError('Invalid profile store')
    return data


def format_registration_date(value):
    raw = str(value)
    if raw.isdecimal():
        try:
            timestamp = int(raw)
            if timestamp > 10 ** 10:
                timestamp /= 1000
            return time.strftime('%d.%m.%Y', time.localtime(timestamp))
        except (OverflowError, OSError, ValueError):
            return 'Не указано'
    return raw


@app.route('/api/user-profile', methods=['GET'])
@require_telegram_identity
def get_user_profile(user_id):
    try:
        profile = load_profile_store().get(user_id)
    except (OSError, ValueError):
        return jsonify({'error': 'Profile store unavailable'}), 503
    if not isinstance(profile, dict) or not profile.get('setup_completed'):
        return jsonify({'error': 'Complete your ISS profile in the bot'}), 404
    return jsonify({
        'name': profile.get('name', 'Не указано'),
        'username': profile.get('username', ''),
        'city': profile.get('city', 'Не указано'),
        'registration_date': format_registration_date(
            profile.get('registration_date', 'Не указано')
        ),
    })

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """
    API endpoint для получения данных о погоде
    """
    try:
        if not WEATHER_MODULE_AVAILABLE:
            return jsonify({'error': 'Weather module not available'}), 503

        # Для демонстрации используем координаты Москвы
        # В реальном приложении координаты должны приходить от пользователя
        lat = 55.7558  # Москва
        lon = 37.6173

        # Импортируем asyncio для работы с асинхронной функцией
        import asyncio

        # Создаем event loop для выполнения асинхронной функции
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        try:
            weather_data = loop.run_until_complete(get_weather_info(lat, lon))

            # Форматируем данные для Mini App
            weather_info = {
                'city': 'Москва',  # В будущем можно определять город по координатам
                'temperature': weather_data['current_temp'],
                'condition': weather_data['forecast']['day']['condition'].capitalize(),
                'feels_like': weather_data['feels_like']
            }

            print(f"Weather API Response: {weather_info}")
            return jsonify(weather_info)

        finally:
            loop.close()

    except Exception as e:
        print(f"Weather API Error: {str(e)}")
        import traceback
        traceback.print_exc()

        # Возвращаем демо-данные в случае ошибки
        return jsonify({
            'city': 'Москва',
            'temperature': 12,
            'condition': 'Солнечно',
            'feels_like': 10
        })

@app.route('/api/user-settings', methods=['GET'])
@require_telegram_identity
def get_user_settings(user_id):
    try:
        profile = load_profile_store().get(user_id)
    except (OSError, ValueError):
        return jsonify({'error': 'Profile store unavailable'}), 503
    if not isinstance(profile, dict) or not profile.get('setup_completed'):
        return jsonify({'error': 'Complete your ISS profile in the bot'}), 404
    return jsonify({setting: profile.get(setting) is not False for setting in SETTINGS})


@app.route('/api/user-settings', methods=['POST'])
@require_telegram_identity
def update_user_settings(user_id):
    data = request.get_json(silent=True)
    if (not isinstance(data, dict) or set(data) != {'setting', 'value'}
        or not isinstance(data['setting'], str)
        or data['setting'] not in SETTINGS or type(data['value']) is not bool):
        return jsonify({'error': 'A supported boolean setting is required'}), 400
    try:
        users = load_profile_store()
        profile = users.get(user_id)
        if not isinstance(profile, dict) or not profile.get('setup_completed'):
            return jsonify({'error': 'Complete your ISS profile in the bot'}), 404
        profile[data['setting']] = data['value']
        # The canary still uses a shared JSON store. Keep an individual rewrite atomic.
        path = Path(USERS_DATA_FILE)
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent,
                                         delete=False) as fp:
            temporary_path = Path(fp.name)
            try:
                json.dump(users, fp, ensure_ascii=False, indent=2)
                fp.flush()
                fp.close()
                temporary_path.replace(path)
            finally:
                temporary_path.unlink(missing_ok=True)
        return jsonify({'success': True})
    except (OSError, ValueError):
        return jsonify({'error': 'Settings save failed'}), 503


@app.route('/src/<name>')
def icons(name):
    if name not in {'iss.svg', 'points.svg'}:
        abort(404)
    return send_from_directory(APP_ROOT / 'src', name)


@app.route('/points')
def points():
    """Отдаем страницу Points"""
    return send_from_directory(APP_ROOT, 'points.html')

@app.route('/settings')
def settings():
    """Отдаем страницу Settings"""
    return send_from_directory(APP_ROOT, 'settings.html')

@app.route('/')
def index():
    """Отдаем статический HTML файл"""
    return send_from_directory(APP_ROOT, 'index.html')

@app.route('/styles.css')
def styles():
    """Отдаем CSS файл"""
    return send_from_directory(APP_ROOT, 'styles.css')

if __name__ == '__main__':
    # Получаем порт из переменной окружения (для Render.com)
    port = int(os.environ.get('PORT', 5000))
    # Слушаем на всех интерфейсах (для production)
    app.run(host='0.0.0.0', port=port, debug=False)
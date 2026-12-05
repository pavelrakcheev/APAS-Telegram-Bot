from hashlib import sha256
import hmac
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import time
from urllib.parse import urlencode

import pytest


@pytest.fixture
def mini_app(monkeypatch, tmp_path):
    module_path = Path(__file__).resolve().parents[1] / "Mini App" / "app.py"
    spec = spec_from_file_location("apas_test_mini_app", module_path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    path = tmp_path / "synthetic-store.json"
    path.write_text(json.dumps({
        "17": {
            "setup_completed": True,
            "name": "Sample User",
            "username": "demo",
            "city": "Example City",
            "registration_date": "01.01.2026",
        },
    }), encoding="utf-8")
    monkeypatch.setattr(module, "USERS_DATA_FILE", path)
    monkeypatch.setattr(module.time, "time", lambda: 1_767_225_600)
    key = sha256(b"unit test fixture key").digest()
    monkeypatch.setenv("APAS_TELEGRAM_INIT_DATA_KEY", key.hex())
    fields = {
        "auth_date": str(int(time.time())),
        "query_id": "public example + 1",
        "user": json.dumps({"id": 17, "first_name": "Sample"}, separators=(",", ":")),
    }
    message = "\n".join(f"{k}={v}" for k, v in sorted(fields.items()))
    fields["hash"] = hmac.new(key, message.encode("utf-8"), sha256).hexdigest()
    header = {"X-Telegram-Init-Data": urlencode(fields)}
    return module.app.test_client(), header


def test_verified_session_can_read_own_profile_and_settings(mini_app):
    client, header = mini_app
    profile = client.get("/api/user-profile", headers=header)
    assert profile.status_code == 200
    assert profile.get_json() == {
        "name": "Sample User", "username": "demo",
        "city": "Example City", "registration_date": "01.01.2026",
    }
    assert profile.headers["Cache-Control"] == "no-store"
    settings = client.get("/api/user-settings", headers=header)
    assert settings.status_code == 200
    assert settings.get_json()["streaming_enabled"] is True


def test_verified_session_can_save_own_settings(mini_app):
    client, header = mini_app
    payload = {"setting": "streaming_enabled", "value": False}
    response = client.post("/api/user-settings", json=payload, headers=header)
    assert response.status_code == 200
    assert client.get("/api/user-settings", headers=header).get_json()["streaming_enabled"] is False


@pytest.mark.parametrize("header", [{}, {"X-Telegram-Init-Data": "unavailable"}])
def test_private_endpoints_require_a_valid_session(mini_app, header):
    client, _ = mini_app
    for path in ("/api/user-profile", "/api/user-settings"):
        response = client.get(path, headers=header)
        assert response.status_code == 401
        assert response.headers["Cache-Control"] == "no-store"
    response = client.post("/api/user-settings", headers=header)
    assert response.status_code == 401


def test_no_key_leaves_private_api_unavailable(mini_app, monkeypatch):
    client, header = mini_app
    monkeypatch.delenv("APAS_TELEGRAM_INIT_DATA_KEY")
    assert client.get("/api/user-profile", headers=header).status_code == 503


def test_session_has_a_finite_lifetime(mini_app, monkeypatch):
    client, header = mini_app
    now = time.time()
    monkeypatch.setattr(time, "time", lambda: now + 3601)
    assert client.get("/api/user-profile", headers=header).status_code == 401


def test_public_pages_and_icons_still_load(mini_app):
    client, _ = mini_app
    for path in ("/", "/settings", "/points", "/styles.css", "/src/iss.svg", "/src/points.svg"):
        assert client.get(path).status_code == 200


def test_unrecognized_setting_is_rejected(mini_app):
    client, header = mini_app
    payload = {"setting": "unrecognized_option", "value": False}
    assert client.post("/api/user-settings", json=payload, headers=header).status_code == 400

from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest


@pytest.mark.asyncio
@pytest.mark.parametrize("button", ["guest_back", "guest_signup"])
async def test_guest_buttons_can_open_the_start_menu(monkeypatch, button):
    from Commands import guest, start

    monkeypatch.setattr(guest, "load_user_data", Mock())
    monkeypatch.setattr(start, "load_user_data", Mock())
    lookup = Mock(return_value=None)
    monkeypatch.setattr(start, "find_user_id_by_username", lookup)
    reply = AsyncMock()
    message = SimpleNamespace(reply_text=reply)
    callback = SimpleNamespace(data=button, message=message, answer=AsyncMock())
    update = SimpleNamespace(
        message=None,
        effective_message=message,
        effective_user=SimpleNamespace(id=123),
        effective_chat=None,
        callback_query=callback,
    )
    context = SimpleNamespace(user_data={}, args=["profile_stale"])
    await guest.handle_guest_callback(update, context)

    callback.answer.assert_awaited_once()
    reply.assert_awaited_once()
    assert "Привет" in reply.call_args.args[0]
    lookup.assert_not_called()


def test_alice_state_survives_reload(monkeypatch, tmp_path):
    from Modes.Alice import alice

    state_file = tmp_path / "alice-states.json"
    monkeypatch.setattr(alice, "ALICE_STATE_FILE", state_file)
    monkeypatch.setattr(alice, "alice_states", {})
    alice.alice_states[123] = {"active": True, "model": "pro", "conversation": []}
    alice.save_alice_states()
    alice.alice_states.clear()
    alice.load_alice_states()

    assert alice.is_alice_mode_active(123)
    assert alice.alice_states[123]["model"] == "pro"


@pytest.mark.asyncio
async def test_yandex_request_uses_timeout_off_event_loop(monkeypatch):
    import threading

    from Models import yandex

    loop_thread = threading.get_ident()
    seen = {}

    def fake_post(*args, **kwargs):
        seen["timeout"] = kwargs.get("timeout")
        seen["thread"] = threading.get_ident()
        return SimpleNamespace(
            raise_for_status=Mock(),
            json=lambda: {"result": {"alternatives": [{"message": {"text": "test reply"}}]}},
        )

    monkeypatch.setattr(yandex.requests, "post", fake_post)
    selected_model = next(iter(yandex.YANDEX_MODELS.values()))
    assert await yandex.generate_yandex_response(selected_model, "test system", "hello") == "test reply"
    assert seen["thread"] != loop_thread
    assert seen["timeout"] == (5, 30)

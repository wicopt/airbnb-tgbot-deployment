import httpx
import logging

logger = logging.getLogger(__name__)


class AuthMiddleware(BaseMiddleware):
    def __init__(self, auth_client: AuthClient):
        self.auth_client = auth_client

    async def __call__(self, handler, event, data):
        user_id = str(event.from_user.id)

        if event.text and event.text.startswith("/join"):
            data["user_id"] = user_id
            data["group_id"] = None
            return await handler(event, data)

        try:
            group_id = await self.auth_client.get_user_group(user_id)
        except httpx.HTTPError:
            logger.exception("auth-service unreachable")
            await event.answer("⚠️ Сервис авторизации недоступен, попробуйте позже.")
            return

        data["user_id"] = user_id
        data["group_id"] = group_id

        if not group_id:
            await event.answer("⛔ У вас нет доступа. Используйте /join для входа.")
            return

        return await handler(event, data)
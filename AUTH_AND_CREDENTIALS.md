# Split.io Connector — Auth & Credentials Standard

**Compliance:** AUTH_AND_CREDENTIALS_STANDARD.md (B1–B10)

## Схема аутентификации
- **Метод:** Admin API Key (Authorization: Bearer <key>)
- **Хранение:** Секреты сохраняются изолированно в хранилище секретов платформы Imperal.
- **Валидация:** При сохранении ключа выполняется тестовый запрос `GET /internal/api/v2/workspaces`.
- **Отключение:** Удаление локальных ключей без воздействия на аккаунт вендора.

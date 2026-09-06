# Split.io Connector — Discovery

**Vendor:** Split.io (https://split.io)  
**API Base URL:** `https://api.split.io/internal/api/v2`  
**Authentication:** Admin API Key (Authorization: Bearer <key>)

## Архитектура API
- **Ключевые сущности:** сплиты/флаги (/splits), определения в окружениях (/splits/ws/{workspaceId}/environments/{environmentId}), типы трафика (/trafficTypes)
- **Формат обмена данными:** JSON / HTTPS REST.
- **Обработка ошибок:** Стандартные HTTP-коды (400, 401, 403, 404, 429, 500) с типизацией ответа.
- **Тестовая точка проверки подключения:** `GET /internal/api/v2/workspaces`.

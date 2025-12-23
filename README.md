# Лабораторная работа: OAuth 2.0 в Python

## Описание

Этот репозиторий содержит практическую реализацию OAuth 2.0 протокола в Python с использованием библиотеки `requests-oauthlib`.

## Файлы проекта

### Основные файлы

- **`oauth_client.py`** - Реализация Authorization Code Flow для GitHub OAuth
- **`token_refresh_client.py`** - Демонстрация получения и обновления токенов (Google OAuth)
- **`client_credentials_client.py`** - Реализация Client Credentials Flow

### Вспомогательные файлы

- **`token.json`** - Файл для хранения токенов (создается автоматически)
- **`token_with_refresh.json`** - Файл для хранения токенов с refresh token
- **`client_credentials_token.json`** - Файл для хранения токенов Client Credentials Flow

## Установка и настройка

### Требования

- Python 3.11+
- Библиотеки: `requests`, `requests-oauthlib`

### Установка зависимостей

```bash
pip install requests requests-oauthlib
```

### Настройка OAuth приложений

#### Для GitHub OAuth (oauth_client.py)

1. Перейдите в [GitHub Developer Settings](https://github.com/settings/developers)
2. Создайте новое OAuth приложение
3. Установите Redirect URI: `http://localhost:8000/callback`
4. Получите `CLIENT_ID` и `CLIENT_SECRET`

#### Для Google OAuth (token_refresh_client.py)

1. Перейдите в [Google Cloud Console](https://console.cloud.google.com/)
2. Создайте проект и включите Google+ API
3. Создайте OAuth 2.0 credentials
4. Установите Authorized redirect URIs: `http://localhost:8000/callback`
5. Получите `CLIENT_ID` и `CLIENT_SECRET`

### Переменные окружения

Создайте файл `.env` или установите переменные окружения:

```bash
export CLIENT_ID=ваш_client_id
export CLIENT_SECRET=ваш_client_secret
```

## Использование

### Authorization Code Flow (GitHub)

```bash
python oauth_client.py
```

Этот скрипт:
1. Создает OAuth2 сессию
2. Генерирует URL для авторизации
3. Получает authorization code от пользователя
4. Обменивает код на access token
5. Делает запрос к API GitHub для получения информации о пользователе

### Token Refresh (Google)

```bash
python token_refresh_client.py
```

Интерактивное меню с возможностями:
1. Получение нового токена с refresh token
2. Обновление существующего токена
3. Получение информации о пользователе

### Client Credentials Flow

```bash
python client_credentials_client.py
```

Демонстрирует сервер-серверный поток OAuth без участия пользователя.

## OAuth 2.0 Концепции

### Основные роли

1. **Resource Owner** - Владелец ресурса (пользователь)
2. **Client** - Приложение, запрашивающее доступ
3. **Authorization Server** - Сервер, выдающий токены
4. **Resource Server** - Сервер, хранящий защищенные ресурсы

### Типы токенов

- **Access Token** - Краткосрочный токен для доступа к ресурсам
- **Refresh Token** - Долгосрочный токен для получения новых access token

### Scopes

Области доступа, определяющие, к каким ресурсам может получить доступ приложение:
- `read:user` - Чтение информации о пользователе
- `user:email` - Доступ к email пользователя
- `offline_access` - Возможность получения refresh token

## Безопасность

### Рекомендации

1. **Никогда не храните client_secret в публичных репозиториях**
2. **Используйте HTTPS в production**
3. **Проверяйте срок действия токенов**
4. **Обрабатывайте ошибки OAuth**
5. **Используйте state параметр для защиты от CSRF**

### Best Practices

- Храните credentials в переменных окружениях
- Используйте менеджеры секретов в production
- Реализуйте обработку ошибок
- Проверяйте истечение срока действия токенов

## Контрольные вопросы

1. **Перечислите основные роли в протоколе OAuth 2.0 и кратко опишите их функции.**
   
   - Resource Owner: Пользователь, владелец ресурсов
   - Client: Приложение, запрашивающее доступ
   - Authorization Server: Сервер, выдающий токены
   - Resource Server: Сервер с защищенными ресурсами

2. **Что такое Authorization Code и зачем он нужен?**
   
   Authorization Code - это временный код, который выдается после успешной аутентификации пользователя. Он нужен для безопасного обмена на access token без передачи credentials по сети.

3. **Почему параметр state важен в запросе на авторизацию?**
   
   Параметр state защищает от CSRF-атак. Он позволяет клиенту убедиться, что ответ пришел от того же сеанса, в котором был инициирован запрос.

4. **Чем отличается Authorization Code Flow от Client Credentials Flow?**
   
   - Authorization Code Flow требует участия пользователя и используется для доступа к ресурсам пользователя
   - Client Credentials Flow не требует пользователя и используется для доступа к ресурсам самого приложения

5. **В каких случаях используется refresh token и какова его роль?**
   
   Refresh token используется для получения новых access token без повторной аутентификации пользователя. Он имеет длительный срок действия и позволяет поддерживать сессию пользователя.

## Примеры использования

### Простой пример Authorization Code Flow

```python
from requests_oauthlib import OAuth2Session

# Конфигурация
CLIENT_ID = "ваш_client_id"
CLIENT_SECRET = "ваш_client_secret"
REDIRECT_URI = "http://localhost:8000/callback"
AUTH_URL = "https://github.com/login/oauth/authorize"
TOKEN_URL = "https://github.com/login/oauth/access_token"

# Создание сессии
oauth = OAuth2Session(CLIENT_ID, redirect_uri=REDIRECT_URI)

# Получение URL авторизации
auth_url, state = oauth.authorization_url(AUTH_URL)
print(f"Перейдите по ссылке: {auth_url}")

# Получение кода от пользователя
redirect_response = input("Введите URL перенаправления: ")

# Получение токена
token = oauth.fetch_token(TOKEN_URL, 
                         authorization_response=redirect_response,
                         client_secret=CLIENT_SECRET)

# Использование токена
response = oauth.get("https://api.github.com/user")
print(response.json())
```

## Troubleshooting

### Распространенные ошибки

1. **Invalid client credentials**
   - Проверьте правильность CLIENT_ID и CLIENT_SECRET
   - Убедитесь, что приложение зарегистрировано

2. **Redirect URI mismatch**
   - Проверьте, что redirect_uri совпадает с зарегистрированным
   - Убедитесь в точном совпадении (включая trailing slash)

3. **Scope not allowed**
   - Проверьте, что запрашиваемые scopes разрешены для приложения
   - Убедитесь, что scopes указаны правильно

4. **Token expired**
   - Реализуйте механизм обновления токенов
   - Проверяйте срок действия токенов перед использованием

## Дополнительные ресурсы

- [OAuth 2.0 Specification](https://tools.ietf.org/html/rfc6749)
- [GitHub OAuth Documentation](https://docs.github.com/en/developers/apps/building-oauth-apps)
- [Google OAuth 2.0 Documentation](https://developers.google.com/identity/protocols/oauth2)
- [requests-oauthlib Documentation](https://requests-oauthlib.readthedocs.io/)

## Лицензия

Этот проект предназначен для образовательных целей.

from requests_oauthlib import OAuth2Session
import os
import json

# Конфигурация OAuth 2.0 для Client Credentials Flow
CLIENT_ID = os.environ.get("CLIENT_ID")
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")

# Пример для GitHub API (но Client Credentials обычно используется для сервер-серверных взаимодействий)
TOKEN_URL = "https://github.com/login/oauth/access_token"

# Для Client Credentials Flow обычно используется другой endpoint
# Например, для некоторых API:
# TOKEN_URL = "https://api.example.com/oauth/token"

def get_client_credentials_token():
    """Получение токена через Client Credentials Flow"""
    print("=== Client Credentials Flow ===")
    print("Этот поток используется для сервер-серверных взаимодействий")
    print("Когда клиенту нужно получить доступ к своим собственным ресурсам")
    print()
    
    # Проверка наличия credentials
    if not CLIENT_ID or not CLIENT_SECRET:
        print("Ошибка: Необходимо установить переменные окружения CLIENT_ID и CLIENT_SECRET")
        return None
    
    # Создание OAuth2 сессии для Client Credentials Flow
    # В этом потоке не используется redirect_uri и authorization_code
    oauth = OAuth2Session(CLIENT_ID)
    
    try:
        # Запрос токена с использованием client credentials
        token = oauth.fetch_token(
            TOKEN_URL,
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            grant_type='client_credentials'
        )
        
        print("Токен успешно получен!")
        print(f"Access Token: {token.get('access_token', '***')}")
        print(f"Token Type: {token.get('token_type', 'N/A')}")
        print(f"Expires in: {token.get('expires_in', 'N/A')} seconds")
        print(f"Scope: {token.get('scope', 'N/A')}")
        
        # Сохранение токена
        with open('client_credentials_token.json', 'w') as f:
            json.dump(token, f, indent=2)
        print("Токен сохранен в файл client_credentials_token.json")
        
        return token
        
    except Exception as e:
        print(f"Ошибка при получении токена: {e}")
        return None

def use_token_for_api_call(token, api_url):
    """Использование токена для вызова API"""
    print(f"\n=== Вызов API: {api_url} ===")
    
    # Создание OAuth2 сессии с полученным токеном
    oauth = OAuth2Session(CLIENT_ID, token=token)
    
    try:
        # Выполнение запроса к API
        response = oauth.get(api_url)
        
        if response.status_code == 200:
            data = response.json()
            print("Успешный ответ от API:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            print(f"Ошибка при запросе: {response.status_code}")
            print(f"Ответ: {response.text}")
            
    except Exception as e:
        print(f"Ошибка при выполнении запроса: {e}")

def main():
    print("=== OAuth 2.0 Client Credentials Flow Demo ===")
    print("Этот поток используется для:")
    print("- Сервер-серверных взаимодействий")
    print("- Доступа к ресурсам самого приложения")
    print("- Сценариев, где нет конечного пользователя")
    print()
    
    # Получение токена
    token = get_client_credentials_token()
    if not token:
        print("Не удалось получить токен. Завершение.")
        return
    
    print("\n=== Client Credentials Flow vs Authorization Code Flow ===")
    print("Различия:")
    print("1. Authorization Code Flow:")
    print("   - Требует участие пользователя")
    print("   - Используется для доступа к ресурсам пользователя")
    print("   - Возвращает authorization_code, который обменивается на access_token")
    print("   - Использует redirect_uri")
    print()
    print("2. Client Credentials Flow:")
    print("   - Не требует участия пользователя")
    print("   - Используется для доступа к ресурсам самого приложения")
    print("   - Прямо возвращает access_token")
    print("   - Не использует redirect_uri")
    print("   - Подходит для backend-to-backend взаимодействий")
    print()
    
    # Пример использования токена (если бы у нас был подходящий API)
    # use_token_for_api_call(token, "https://api.example.com/data")
    
    print("Client Credentials Flow завершен.")
    print("Токен сохранен и может быть использован для последующих API вызовов.")

if __name__ == "__main__":
    main()

from requests_oauthlib import OAuth2Session
import os
import json

# Конфигурация OAuth 2.0
# Для тестирования можно использовать GitHub OAuth
CLIENT_ID = os.environ.get("CLIENT_ID")
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")
REDIRECT_URI = "http://localhost:8000/callback"

# GitHub OAuth endpoints
AUTHORIZATION_BASE_URL = "https://github.com/login/oauth/authorize"
TOKEN_URL = "https://github.com/login/oauth/access_token"
USER_INFO_URL = "https://api.github.com/user"

# Области доступа (scopes)
SCOPE = ["read:user", "user:email"]

def main():
    print("=== OAuth 2.0 Authorization Code Flow ===")
    print("Эта программа демонстрирует реализацию OAuth 2.0 Authorization Code Flow")
    print()
    
    # Проверка наличия credentials
    if not CLIENT_ID or not CLIENT_SECRET:
        print("Ошибка: Необходимо установить переменные окружения CLIENT_ID и CLIENT_SECRET")
        print("Пример:")
        print("set CLIENT_ID=ваш_client_id")
        print("set CLIENT_SECRET=ваш_client_secret")
        print()
        print("Или создайте файл .env с этими переменными")
        return
    
    # Создание OAuth2 сессии
    print("1. Создание OAuth2 сессии...")
    oauth = OAuth2Session(CLIENT_ID, redirect_uri=REDIRECT_URI, scope=SCOPE)
    
    # Генерация URL для авторизации
    print("2. Генерация URL авторизации...")
    authorization_url, state = oauth.authorization_url(AUTHORIZATION_BASE_URL)
    print(f"   State: {state}")
    print()
    print("Перейдите по следующей ссылке для авторизации:")
    print(authorization_url)
    print()
    print("После авторизации вы будете перенаправлены на redirect_uri с кодом авторизации.")
    print("Скопируйте полный URL из адресной строки и вставьте его ниже.")
    print()
    
    # Получение URL перенаправления от пользователя
    redirect_response = input("Введите полный URL перенаправления: ")
    
    # Обмен кода авторизации на access token
    print()
    print("3. Обмен кода авторизации на access token...")
    try:
        token = oauth.fetch_token(
            TOKEN_URL,
            authorization_response=redirect_response,
            client_secret=CLIENT_SECRET
        )
        print("   Токен успешно получен!")
        print(f"   Access Token: {token.get('access_token', '***')}")
        print(f"   Token Type: {token.get('token_type', 'N/A')}")
        print(f"   Expires in: {token.get('expires_in', 'N/A')} seconds")
        print(f"   Scope: {token.get('scope', 'N/A')}")
        print()
        
        # Сохранение токена в файл для последующего использования
        with open('token.json', 'w') as f:
            json.dump(token, f, indent=2)
        print("Токен сохранен в файл token.json")
        print()
        
    except Exception as e:
        print(f"Ошибка при получении токена: {e}")
        return
    
    # Использование access token для доступа к защищенному ресурсу
    print("4. Запрос информации о пользователе...")
    try:
        response = oauth.get(USER_INFO_URL)
        if response.status_code == 200:
            user_data = response.json()
            print("   Информация о пользователе:")
            print(f"   - Имя: {user_data.get('name', 'N/A')}")
            print(f"   - Логин: {user_data.get('login', 'N/A')}")
            print(f"   - Email: {user_data.get('email', 'N/A')}")
            print(f"   - ID: {user_data.get('id', 'N/A')}")
            print(f"   - URL профиля: {user_data.get('html_url', 'N/A')}")
        else:
            print(f"   Ошибка при запросе данных: {response.status_code}")
            print(f"   Ответ: {response.text}")
    except Exception as e:
        print(f"Ошибка при запросе данных: {e}")
    
    print()
    print("=== OAuth 2.0 Authorization Code Flow завершен ===")

if __name__ == "__main__":
    main()

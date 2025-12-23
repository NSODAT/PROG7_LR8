from requests_oauthlib import OAuth2Session
import os
import json
import time

# Конфигурация OAuth 2.0 для Google API (пример с refresh token)
CLIENT_ID = os.environ.get("CLIENT_ID")
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")
REDIRECT_URI = "http://localhost:8000/callback"

# Google OAuth endpoints
AUTHORIZATION_BASE_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
USER_INFO_URL = "https://www.googleapis.com/oauth2/v2/userinfo"

# Области доступа (scopes)
SCOPE = ["https://www.googleapis.com/auth/userinfo.profile", "https://www.googleapis.com/auth/userinfo.email"]

def save_token(token):
    """Сохранение токена в файл"""
    with open('token_with_refresh.json', 'w') as f:
        json.dump(token, f, indent=2)
    print("Токен сохранен в файл token_with_refresh.json")

def load_token():
    """Загрузка токена из файла"""
    try:
        with open('token_with_refresh.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def get_new_token():
    """Получение нового токена через Authorization Code Flow"""
    print("=== Получение нового токена ===")
    
    # Проверка наличия credentials
    if not CLIENT_ID or not CLIENT_SECRET:
        print("Ошибка: Необходимо установить переменные окружения CLIENT_ID и CLIENT_SECRET")
        return None
    
    # Создание OAuth2 сессии с offline_access для получения refresh token
    oauth = OAuth2Session(
        CLIENT_ID, 
        redirect_uri=REDIRECT_URI, 
        scope=SCOPE + ["offline_access"],  # Добавляем offline_access для получения refresh token
        auto_refresh_url=TOKEN_URL,
        auto_refresh_kwargs={
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET,
        }
    )
    
    # Генерация URL для авторизации
    authorization_url, state = oauth.authorization_url(AUTHORIZATION_BASE_URL)
    print(f"State: {state}")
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
    try:
        token = oauth.fetch_token(
            TOKEN_URL,
            authorization_response=redirect_response,
            client_secret=CLIENT_SECRET
        )
        
        print("Токен успешно получен!")
        print(f"Access Token: {token.get('access_token', '***')}")
        print(f"Refresh Token: {token.get('refresh_token', '***')}")
        print(f"Expires in: {token.get('expires_in', 'N/A')} seconds")
        
        # Сохранение токена
        save_token(token)
        return token
        
    except Exception as e:
        print(f"Ошибка при получении токена: {e}")
        return None

def refresh_token():
    """Обновление токена с использованием refresh token"""
    print("=== Обновление токена ===")
    
    # Загрузка существующего токена
    token = load_token()
    if not token:
        print("Токен не найден. Сначала получите новый токен.")
        return None
    
    # Проверка, есть ли refresh token
    if 'refresh_token' not in token:
        print("Refresh token отсутствует в сохраненном токене.")
        print("Возможно, токен был получен без scope 'offline_access'.")
        return None
    
    # Создание OAuth2 сессии для обновления токена
    oauth = OAuth2Session(
        CLIENT_ID,
        token=token,
        auto_refresh_url=TOKEN_URL,
        auto_refresh_kwargs={
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET,
        }
    )
    
    try:
        # Обновление токена
        new_token = oauth.refresh_token(
            TOKEN_URL,
            refresh_token=token['refresh_token'],
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET
        )
        
        print("Токен успешно обновлен!")
        print(f"Новый Access Token: {new_token.get('access_token', '***')}")
        print(f"Refresh Token: {new_token.get('refresh_token', '***')}")
        print(f"Expires in: {new_token.get('expires_in', 'N/A')} seconds")
        
        # Сохранение обновленного токена
        save_token(new_token)
        return new_token
        
    except Exception as e:
        print(f"Ошибка при обновлении токена: {e}")
        return None

def get_user_info():
    """Получение информации о пользователе"""
    print("=== Получение информации о пользователе ===")
    
    # Загрузка токена
    token = load_token()
    if not token:
        print("Токен не найден. Сначала получите новый токен.")
        return
    
    # Создание OAuth2 сессии
    oauth = OAuth2Session(CLIENT_ID, token=token)
    
    try:
        response = oauth.get(USER_INFO_URL)
        if response.status_code == 200:
            user_data = response.json()
            print("Информация о пользователе:")
            print(f"- Имя: {user_data.get('name', 'N/A')}")
            print(f"- Email: {user_data.get('email', 'N/A')}")
            print(f"- ID: {user_data.get('id', 'N/A')}")
            print(f"- Фото: {user_data.get('picture', 'N/A')}")
        else:
            print(f"Ошибка при запросе данных: {response.status_code}")
            print(f"Ответ: {response.text}")
    except Exception as e:
        print(f"Ошибка при запросе данных: {e}")

def main():
    print("=== OAuth 2.0 Token Refresh Demo ===")
    print("Эта программа демонстрирует получение и обновление токенов OAuth 2.0")
    print()
    
    while True:
        print("\nВыберите действие:")
        print("1. Получить новый токен (с refresh token)")
        print("2. Обновить существующий токен")
        print("3. Получить информацию о пользователе")
        print("4. Выход")
        
        choice = input("\nВаш выбор (1-4): ")
        
        if choice == '1':
            get_new_token()
        elif choice == '2':
            refresh_token()
        elif choice == '3':
            get_user_info()
        elif choice == '4':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите 1-4.")

if __name__ == "__main__":
    main()

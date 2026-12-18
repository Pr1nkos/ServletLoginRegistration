# ServletLoginRegistration

Учебное веб-приложение на Jakarta Servlet: регистрация и вход пользователей, список товаров, переключение языка. Данные хранятся в JSON-файлах (Jackson).

- `servlet/` — `LoginServlet`, `RegistrationServlet`, `ProductServlet`, `LanguageServlet`
- `filter/` — авторизация, проверка параметров регистрации, язык, ограничение HTTP-методов
- `service/validation/` — валидаторы логина и пароля
- `dao/` — `BaseDAO` с файловым хранилищем

**Стек:** Java 21, Jakarta Servlet / JSTL, Maven (WAR), Jackson. Деплой на Tomcat 10.1+.

## Сборка и запуск

```bash
mvn clean package
# скопируйте target/*.war в webapps/ вашего Tomcat 10.1+
```

## Сессии

Tomcat использует только cookie с HttpOnly для идентификатора сессии. Тайм-аут бездействия составляет 30 минут. Клиенту нужны cookie. Для HTTPS включите Secure и настройте SameSite в контейнере. Проверка дескриптора из корня проекта — `python -m unittest discover -s tests` (Python 3.9+).

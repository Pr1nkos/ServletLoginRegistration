# ServletLoginRegistration

Учебное веб-приложение на Jakarta Servlet: регистрация и вход пользователей, список товаров, переключение языка. Данные хранятся в JSON-файлах (Jackson).

- `servlet/` — `LoginServlet`, `RegistrationServlet`, `ProductServlet`, `LanguageServlet`
- `filter/` — авторизация, проверка параметров регистрации, язык, ограничение HTTP-методов
- `service/validation/` — валидаторы логина и пароля
- `dao/` — `BaseDAO` с файловым хранилищем

**Стек:** Java 21, Jakarta Servlet / JSTL, Maven (WAR), Jackson. Деплой на Tomcat 10+.

## Сборка и запуск

```bash
mvn clean package
# скопируйте target/*.war в webapps/ вашего Tomcat 10+
```

import { useState } from "react";
import UserService from "../API/userService";

function AuthForm({ onAuthSuccess }) {
  const [isLogin, setIsLogin] = useState(true);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!username.trim() || !password.trim()) {
      setError("Заполните все поля");
      return;
    }

    try {
      let data;
      if (isLogin) {
        data = await UserService.login(username, password);
      } else {
        data = await UserService.register(username, password);
      }
      onAuthSuccess(data.access_token);
    } catch (err) {
      const detail = err.response?.data?.detail;
      setError(typeof detail === "string" ? detail : "Ошибка авторизации");
    }
  };

  return (
    <div className="auth-container">
      <h2>{isLogin ? "Вход" : "Регистрация"}</h2>
      <form className="auth-form" onSubmit={handleSubmit}>
        <input 
          type="text"
          placeholder="Логин" 
          value={username} 
          onChange={(e) => setUsername(e.target.value)} 
        />
        <input 
          type="password" 
          placeholder="Пароль" 
          value={password} 
          onChange={(e) => setPassword(e.target.value)} 
        />
        <button type="submit" className="btn-main">
          {isLogin ? "Войти" : "Создать аккаунт"}
        </button>
      </form>
      {error && <p className="error-msg">{error}</p>}
      <button className="btn-secondary" onClick={() => setIsLogin(!isLogin)}>
        {isLogin ? "Нет аккаунта? Регистрация" : "Уже есть аккаунт? Вход"}
      </button>
    </div>
  );
}

export default AuthForm;

import { useState, useEffect, useRef } from "react";

function Chat({ token, onLogout }) {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState("");
  const socket = useRef(null);
  const messagesEndRef = useRef(null);

  const currentUsername = JSON.parse(atob(token.split('.')[1])).sub;

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    const wsUrl = `ws://localhost:8000/ws/${token}`;
    socket.current = new WebSocket(wsUrl);

    socket.current.onmessage = (event) => {
      setMessages((prev) => [...prev, event.data]);
    };

    socket.current.onclose = (e) => {
      if (e.code === 1008) onLogout();
    };

    return () => {
      if (socket.current) socket.current.close();
    };
  }, [token, onLogout]);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = (e) => {
    e.preventDefault();
    if (inputValue.trim() && socket.current) {
      socket.current.send(inputValue);
      setInputValue("");
    }
  };

  return (
    <div className="chat-container">
      <header className="chat-header">
        <h2>Общий чат</h2>
        <button className="btn-main logout-btn" onClick={onLogout}>Выйти</button>
      </header>
      
      <div className="messages-window">
        {messages.map((msg, index) => {
          const isMine = msg.startsWith(`${currentUsername}:`);
          return (
            <div 
              key={index} 
              className={`message-bubble ${isMine ? 'message-mine' : 'message-other'}`}
            >
              {msg}
            </div>
          );
        })}
        <div ref={messagesEndRef} />
      </div>

      <form className="chat-input-area" onSubmit={sendMessage}>
        <input 
          value={inputValue} 
          onChange={(e) => setInputValue(e.target.value)} 
          placeholder="Введите сообщение..." 
        />
        <button type="submit" className="btn-main send-btn">➤</button>
      </form>
    </div>
  );
}

export default Chat;

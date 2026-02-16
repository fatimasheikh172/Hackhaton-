import React, { useState, useRef, useEffect } from 'react';
import { Send, Bot, User, Sparkles } from 'lucide-react';

interface Message {
  id: number;
  text: string;
  sender: 'user' | 'bot';
}

interface ChatWindowProps {
  onTaskCreated?: (task: any) => void;
}

const ChatWindow: React.FC<ChatWindowProps> = ({ onTaskCreated }) => {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 1,
      text: "Hey 👋 I’m your AI task assistant. Tell me what you want to do.",
      sender: 'bot',
    },
  ]);
  const [inputValue, setInputValue] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const handleSend = () => {
    if (!inputValue.trim()) return;

    const userText = inputValue;

    setMessages((prev) => [
      ...prev,
      { id: Date.now(), text: userText, sender: 'user' },
    ]);
    setInputValue('');

    setTimeout(() => {
      let botReply = "I can help you create, update or plan tasks ✨";

      if (userText.toLowerCase().includes('task')) {
        const taskTitle =
          userText.replace(/create|add|task/gi, '').trim() || 'New Task';

        botReply = `✅ Task **"${taskTitle}"** added successfully.`;

        onTaskCreated?.({
          id: Date.now().toString(),
          title: taskTitle,
          description: `Created via AI chat`,
          status: 'pending',
          priority: 'medium',
          due_date: '',
          tags: ['ai'],
        });
      }

      setMessages((prev) => [
        ...prev,
        { id: Date.now() + 1, text: botReply, sender: 'bot' },
      ]);
    }, 600);
  };

  return (
    <div className="flex flex-col h-full">
      {/* Header (desktop only) */}
      <div className="hidden md:flex items-center gap-2 px-4 py-3 border-b border-white/10 bg-gradient-to-r from-indigo-900/30 to-purple-900/30">
        <Sparkles className="w-4 h-4 text-indigo-400" />
        <span className="text-sm font-semibold text-white">
          AI Task Assistant
        </span>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4 bg-[#0B0B10] md:bg-transparent">
        {messages.map((m) => (
          <div
            key={m.id}
            className={`flex ${
              m.sender === 'user' ? 'justify-end' : 'justify-start'
            }`}
          >
            <div
              className={`
                max-w-[85%] px-4 py-3 rounded-2xl text-sm leading-relaxed
                ${
                  m.sender === 'user'
                    ? 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white rounded-br-sm'
                    : 'bg-white/10 text-white backdrop-blur-md border border-white/10 rounded-bl-sm'
                }
              `}
            >
              <div className="flex items-start gap-2">
                {m.sender === 'bot' && (
                  <Bot className="w-4 h-4 text-indigo-400 mt-0.5" />
                )}
                <span>{m.text}</span>
                {m.sender === 'user' && (
                  <User className="w-4 h-4 text-white/70 mt-0.5" />
                )}
              </div>
            </div>
          </div>
        ))}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="sticky bottom-0 p-3 border-t border-white/10 bg-[#0B0B10] md:bg-black/30 backdrop-blur-md">
        <div className="flex gap-2">
          <input
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            placeholder="Type your message…"
            className="
              flex-1 px-4 py-2 rounded-xl
              bg-white/10 text-white placeholder:text-white/40
              border border-white/10
              focus:outline-none focus:ring-2 focus:ring-indigo-500
            "
          />
          <button
            onClick={handleSend}
            className="
              px-4 rounded-xl
              bg-gradient-to-r from-indigo-600 to-purple-600
              text-white hover:opacity-90 transition
            "
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default ChatWindow;

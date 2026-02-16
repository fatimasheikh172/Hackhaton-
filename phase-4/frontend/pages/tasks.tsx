import React, { useState, useEffect } from 'react';
import Head from 'next/head';
import { useRouter } from 'next/router';
import ProtectedRoute from '../components/ProtectedRoute';
import ChatWindow from '../components/ChatWindow';
import TaskList from '../components/TaskList';
import { Task } from '../types/task';
import {
  Menu,
  Plus,
  Bell,
  User,
  CheckSquare,
  Clock,
  Flag,
  LogOut
} from 'lucide-react';
import { motion } from 'framer-motion';

const TasksPage = () => {
  const router = useRouter();

  /* ================= STATE ================= */
  const [mobileTab, setMobileTab] = useState<'tasks' | 'chat'>('tasks');

  const [tasks, setTasks] = useState<Task[]>(() => {
    if (typeof window !== 'undefined') {
      const saved = localStorage.getItem('tasks');
      if (saved) return JSON.parse(saved);
    }
    return [];
  });

  const [newTask, setNewTask] = useState({
    title: '',
    description: '',
    priority: 'medium' as 'low' | 'medium' | 'high',
    due_date: '',
    tags: [] as string[]
  });

  /* ================= EFFECT ================= */
  useEffect(() => {
    localStorage.setItem('tasks', JSON.stringify(tasks));
  }, [tasks]);

  /* ================= FUNCTIONS ================= */
  const addTask = () => {
    if (!newTask.title.trim()) return;

    const task: Task = {
      id: Date.now().toString(),
      title: newTask.title,
      description: newTask.description,
      status: 'pending',
      priority: newTask.priority,
      due_date: newTask.due_date || null,
      tags: newTask.tags,
      user_id: '',
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    };

    setTasks(prev => [task, ...prev]);
    setNewTask({ 
      title: '', 
      description: '', 
      priority: 'medium',
      due_date: '',
      tags: []
    });
  };

  const toggleTask = (id: string) => {
    setTasks(prev =>
      prev.map(t =>
        t.id === id
          ? { ...t, status: t.status === 'completed' ? 'pending' : 'completed' }
          : t
      )
    );
  };

  const deleteTask = (id: string) => {
    setTasks(prev => prev.filter(t => t.id !== id));
  };

  const handleLogout = () => {
    if (!confirm('Are you sure you want to logout?')) return;
    // Preserve tasks when logging out by only removing auth-related items
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    router.push('/');
  };

  const stats = {
    total: tasks.length,
    pending: tasks.filter(t => t.status === 'pending').length,
    completed: tasks.filter(t => t.status === 'completed').length,
    high: tasks.filter(t => t.priority === 'high' && t.status === 'pending').length
  };

  return (
    <ProtectedRoute>
      <Head>
        <title>TaskFlow Dashboard</title>
      </Head>

      <div className="min-h-screen bg-[#0B0B10] text-white">

        {/* ================= MOBILE VIEW ================= */}
        <div className="md:hidden flex flex-col min-h-screen">

          {/* MOBILE HEADER */}
          <div className="flex items-center justify-between px-4 py-3 border-b border-white/10">
            <Menu />

            <h1 className="font-bold text-lg">TaskFlow</h1>

            <div className="flex gap-4 items-center">
              <button onClick={() => setMobileTab(mobileTab === 'tasks' ? 'chat' : 'tasks')}>
                {mobileTab === 'tasks' ? <User /> : <CheckSquare />}
              </button>

              <button onClick={handleLogout} className="text-red-400">
                <LogOut />
              </button>
            </div>
          </div>

          {/* MOBILE CONTENT */}
          {mobileTab === 'tasks' && (
            <div className="p-4 space-y-4">
              <StatGrid stats={stats} />
              <AddTaskBox newTask={newTask} setNewTask={setNewTask} addTask={addTask} />

              <TaskList
                tasks={tasks}
                onToggleTask={toggleTask}
                onDeleteTask={deleteTask}
                onUpdateTask={() => {}}
              />
            </div>
          )}

          {mobileTab === 'chat' && (
            <div className="flex-1">
              <ChatWindow onTaskCreated={task => setTasks(prev => [task, ...prev])} />
            </div>
          )}
        </div>

        {/* ================= DESKTOP VIEW ================= */}
        <div className="hidden md:flex min-h-screen">

          {/* LEFT */}
          <div className="flex-1 p-8 space-y-6">

            {/* DESKTOP HEADER */}
            <div className="flex justify-between items-center">
              <h1 className="text-2xl font-bold">Dashboard</h1>

              <div className="flex gap-6 items-center">
                <Bell />
                <User />
                <button
                  onClick={handleLogout}
                  className="text-red-400 hover:text-red-500"
                >
                  <LogOut />
                </button>
              </div>
            </div>

            <StatGrid stats={stats} />

            <AddTaskBox newTask={newTask} setNewTask={setNewTask} addTask={addTask} />

            <div className="bg-white/5 rounded-2xl border border-white/10 p-4">
              <TaskList
                tasks={tasks}
                onToggleTask={toggleTask}
                onDeleteTask={deleteTask}
                onUpdateTask={() => {}}
              />
            </div>
          </div>

          {/* RIGHT CHAT */}
          <div className="w-96 border-l border-white/10 bg-white/5 p-4">
            <ChatWindow onTaskCreated={task => setTasks(prev => [task, ...prev])} />
          </div>
        </div>

      </div>
    </ProtectedRoute>
  );
};

/* ================= COMPONENTS ================= */

const StatGrid = ({ stats }: any) => (
  <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
    <StatCard title="Total" value={stats.total} icon={<CheckSquare />} />
    <StatCard title="Pending" value={stats.pending} icon={<Clock />} />
    <StatCard title="Completed" value={stats.completed} icon={<CheckSquare />} />
    <StatCard title="High Priority" value={stats.high} icon={<Flag />} />
  </div>
);

const StatCard = ({ title, value, icon }: any) => (
  <motion.div
    whileHover={{ scale: 1.03 }}
    className="bg-white/5 p-4 rounded-xl border border-white/10 flex justify-between items-center"
  >
    <div>
      <p className="text-sm text-gray-400">{title}</p>
      <p className="text-xl font-bold">{value}</p>
    </div>
    {icon}
  </motion.div>
);

const AddTaskBox = ({ newTask, setNewTask, addTask }: any) => {
  const [newTag, setNewTag] = useState('');

  const addTag = () => {
    if (newTag.trim() && !newTask.tags.includes(newTag.trim())) {
      setNewTask({ ...newTask, tags: [...newTask.tags, newTag.trim()] });
      setNewTag('');
    }
  };

  const removeTag = (tagToRemove: string) => {
    setNewTask({ 
      ...newTask, 
      tags: newTask.tags.filter((tag: string) => tag !== tagToRemove) 
    });
  };

  return (
    <div className="bg-white/5 p-4 rounded-xl border border-white/10 space-y-3">
      <input
        className="w-full p-3 rounded bg-black/30 border border-white/10"
        placeholder="Task title"
        value={newTask.title}
        onChange={e => setNewTask({ ...newTask, title: e.target.value })}
      />

      <textarea
        className="w-full p-3 rounded bg-black/30 border border-white/10"
        placeholder="Description"
        value={newTask.description}
        onChange={e => setNewTask({ ...newTask, description: e.target.value })}
      />

      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className="block text-sm text-gray-400 mb-1">Priority</label>
          <select
            className="w-full p-2 rounded bg-black/30 border border-white/10"
            value={newTask.priority}
            onChange={e => setNewTask({ ...newTask, priority: e.target.value as 'low' | 'medium' | 'high' })}
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
        </div>

        <div>
          <label className="block text-sm text-gray-400 mb-1">Due Date</label>
          <input
            type="date"
            className="w-full p-2 rounded bg-black/30 border border-white/10"
            value={newTask.due_date}
            onChange={e => setNewTask({ ...newTask, due_date: e.target.value })}
          />
        </div>
      </div>

      <div>
        <label className="block text-sm text-gray-400 mb-1">Tags</label>
        <div className="flex">
          <input
            type="text"
            className="flex-1 p-2 rounded-l bg-black/30 border border-white/10"
            placeholder="Add a tag..."
            value={newTag}
            onChange={e => setNewTag(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && (e.preventDefault(), addTag())}
          />
          <button
            type="button"
            onClick={addTag}
            className="px-3 bg-indigo-600 rounded-r"
          >
            Add
          </button>
        </div>

        {newTask.tags.length > 0 && (
          <div className="mt-2 flex flex-wrap gap-2">
            {newTask.tags.map((tag: string, index: number) => (
              <div key={index} className="flex items-center bg-indigo-500/30 text-indigo-200 px-2 py-1 rounded-full text-sm">
                {tag}
                <button
                  type="button"
                  onClick={() => removeTag(tag)}
                  className="ml-1 text-indigo-200 hover:text-white"
                >
                  ×
                </button>
              </div>
            ))}
          </div>
        )}
      </div>

      <button
        onClick={addTask}
        className="w-full py-3 bg-gradient-to-r from-indigo-600 to-purple-700 rounded-lg flex justify-center items-center gap-2"
      >
        <Plus size={18} /> Add Task
      </button>
    </div>
  );
};

export default TasksPage;

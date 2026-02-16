import React, { useState } from 'react';
import { Task } from '../types/task';
import {
  CheckSquare,
  Square,
  MoreVertical,
  Calendar,
  Flag,
  Tag,
  Edit,
  Save,
  X,
  Trash2
} from 'lucide-react';

interface TaskListProps {
  tasks: Task[];
  onToggleTask: (id: string) => void;
  onUpdateTask?: (id: string, updatedTask: Partial<Task>) => void;
  onDeleteTask?: (id: string) => void;
}

const TaskList: React.FC<TaskListProps> = ({
  tasks,
  onToggleTask,
  onUpdateTask,
  onDeleteTask
}) => {
  const [editingTaskId, setEditingTaskId] = useState<string | null>(null);
  const [editedTask, setEditedTask] = useState<Partial<Task>>({});
  const [confirmDeleteId, setConfirmDeleteId] = useState<string | null>(null);

  const handleEditClick = (task: Task) => {
    setEditingTaskId(task.id);
    setEditedTask({
      title: task.title,
      description: task.description,
      priority: task.priority,
      due_date: task.due_date
    });
  };

  const handleSaveClick = (taskId: string) => {
    onUpdateTask?.(taskId, editedTask);
    setEditingTaskId(null);
    setEditedTask({});
  };

  return (
    <div className="divide-y divide-white/10">
      {tasks.map(task => (
        <div
          key={task.id}
          className="p-4 hover:bg-white/5 transition-colors"
        >
          {confirmDeleteId === task.id ? (
            <div className="bg-red-500/10 border border-red-500/20 p-4 rounded-xl flex justify-between">
              <div>
                <p className="text-white font-semibold">
                  Delete "{task.title}"?
                </p>
                <p className="text-sm text-red-300">
                  This action cannot be undone
                </p>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => onDeleteTask?.(task.id)}
                  className="px-3 py-1 bg-red-600 text-white rounded"
                >
                  Delete
                </button>
                <button
                  onClick={() => setConfirmDeleteId(null)}
                  className="px-3 py-1 bg-white/10 text-white rounded"
                >
                  Cancel
                </button>
              </div>
            </div>
          ) : editingTaskId === task.id ? (
            <div className="space-y-3">
              <input
                value={editedTask.title || ''}
                onChange={e => setEditedTask({ ...editedTask, title: e.target.value })}
                className="w-full bg-transparent border-b border-white/30 text-white outline-none"
              />

              <textarea
                value={editedTask.description || ''}
                onChange={e =>
                  setEditedTask({ ...editedTask, description: e.target.value })
                }
                className="w-full bg-transparent border-b border-white/30 text-white outline-none"
              />

              <div className="flex gap-3">
                <select
                  value={editedTask.priority}
                  onChange={e =>
                    setEditedTask({
                      ...editedTask,
                      priority: e.target.value as any
                    })
                  }
                  className="bg-black/30 text-white border border-white/20 rounded px-2 py-1"
                >
                  <option value="low">Low</option>
                  <option value="medium">Medium</option>
                  <option value="high">High</option>
                </select>

                <input
                  type="date"
                  value={editedTask.due_date || ''}
                  onChange={e =>
                    setEditedTask({ ...editedTask, due_date: e.target.value })
                  }
                  className="bg-black/30 text-white border border-white/20 rounded px-2 py-1"
                />
              </div>

              <div className="flex justify-end gap-2">
                <button
                  onClick={() => setEditingTaskId(null)}
                  className="flex items-center gap-1 text-gray-300"
                >
                  <X size={16} /> Cancel
                </button>
                <button
                  onClick={() => handleSaveClick(task.id)}
                  className="flex items-center gap-1 bg-indigo-600 px-3 py-1 rounded text-white"
                >
                  <Save size={16} /> Save
                </button>
              </div>
            </div>
          ) : (
            <div className="flex gap-4">
              <button onClick={() => onToggleTask(task.id)}>
                {task.status === 'completed' ? (
                  <CheckSquare className="text-green-400" />
                ) : (
                  <Square className="text-white/50" />
                )}
              </button>

              <div className="flex-1">
                <div className="flex justify-between items-center">
                  <h3
                    className={`font-semibold ${
                      task.status === 'completed'
                        ? 'line-through text-white/40'
                        : 'text-white'
                    }`}
                  >
                    {task.title}
                  </h3>

                  <div className="flex gap-2">
                    <button
                      onClick={() => handleEditClick(task)}
                      className="text-white/60 hover:text-indigo-400"
                    >
                      <Edit size={16} />
                    </button>
                    <button
                      onClick={() => setConfirmDeleteId(task.id)}
                      className="text-white/60 hover:text-red-400"
                    >
                      <Trash2 size={16} />
                    </button>
                  </div>
                </div>

                <p className="text-sm text-white/70 mt-1">
                  {task.description}
                </p>

                <div className="flex items-center gap-4 mt-3 text-sm text-white/60">
                  <div className="flex items-center gap-1">
                    <Calendar size={14} />
                    {task.due_date || 'No date'}
                  </div>

                  {task.tags?.map((tag: string | number | bigint | boolean | React.ReactElement<any, string | React.JSXElementConstructor<any>> | Iterable<React.ReactNode> | React.ReactPortal | Promise<React.AwaitedReactNode> | null | undefined, i: React.Key | null | undefined) => (
                    <span
                      key={i}
                      className="px-2 py-0.5 bg-indigo-500/20 text-indigo-300 rounded-full text-xs"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>
      ))}
    </div>
  );
};

export default TaskList;

# TaskFlow - Modern Task Management Application

## Overview
TaskFlow is a modern, responsive task management application with AI-powered features, sleek UI, and seamless user experience. The application features a complete redesign with enhanced accessibility, responsive design, and modern aesthetics.

## Key Features

### 🎨 Modern UI/UX
- Sleek, contemporary design with gradient accents
- Responsive layout that works on all devices
- Dark/light mode with system preference detection
- Smooth animations and transitions
- Glassmorphism effects for depth and elegance

### 📱 Responsive Design
- Mobile-first approach with adaptive layouts
- Touch-friendly controls and gestures
- Optimized for all screen sizes (mobile, tablet, desktop)
- Collapsible navigation for smaller screens

### ♿ Accessibility
- Full keyboard navigation support
- ARIA labels and roles for screen readers
- Proper semantic HTML structure
- High contrast mode compatibility
- Focus management and indicators

### 🔐 Authentication
- Secure login and registration system
- Social login options (Google, Facebook, Twitter)
- Password strength validation
- Remember me functionality

### 📋 Task Management
- Create, update, and delete tasks
- Priority levels (low, medium, high)
- Due dates and reminders
- Tagging system for organization
- Task completion tracking

### 🤖 AI Assistant
- Integrated chatbot for task creation
- Natural language processing
- Smart suggestions and recommendations

## Tech Stack
- **Frontend**: Next.js, React, TypeScript
- **Styling**: Tailwind CSS, Framer Motion
- **Icons**: Lucide React
- **State Management**: React Context API
- **Responsive Design**: Mobile-first approach

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd taskflow-frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create environment file:
```bash
cp .env.example .env.local
```

4. Update environment variables in `.env.local`:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

5. Run the development server:
```bash
npm run dev
```

6. Open [http://localhost:3000](http://localhost:3000) in your browser

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL` - Backend API base URL
- `NEXT_PUBLIC_APP_NAME` - Application name (optional)

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run linter

## Folder Structure

```
taskflow-frontend/
├── components/         # Reusable UI components
├── context/            # React context providers
├── lib/                # Utility functions and API clients
├── pages/              # Next.js pages
│   ├── index.tsx       # Home page
│   ├── login.tsx       # Login page
│   ├── register.tsx    # Registration page
│   └── tasks.tsx       # Tasks dashboard
├── public/             # Static assets
├── styles/             # Global styles
└── types/              # TypeScript type definitions
```

## API Integration

The application connects to the backend API for authentication and task management. Ensure the backend server is running before starting the frontend.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
# 🚀 Quick Start Guide

Get your Task Manager App up and running in minutes!

## Prerequisites Check

Before you begin, ensure you have:
- ✅ Node.js (v14+) installed - Check with `node --version`
- ✅ MongoDB installed and running - Check with `mongod --version`
- ✅ npm or yarn - Check with `npm --version`

## 5-Minute Setup

### Step 1: Install Backend Dependencies
```bash
npm install
```

### Step 2: Install Frontend Dependencies
```bash
cd client
npm install
cd ..
```

### Step 3: Configure Environment
The `.env` file is already created with default settings for local development:
```
PORT=5000
MONGODB_URI=mongodb://localhost:27017/taskmanager
JWT_SECRET=your_super_secret_jwt_key_change_this_in_production_123456789
NODE_ENV=development
```

**Important:** Change the JWT_SECRET if deploying to production!

### Step 4: Start MongoDB
```bash
# Make sure MongoDB is running
mongod
```

### Step 5: Start the Application

**Option A: Run Both Servers (Recommended)**

Terminal 1 - Backend:
```bash
npm run dev
```

Terminal 2 - Frontend:
```bash
cd client
npm run dev
```

**Option B: Use npm-run-all (if installed)**
```bash
npm install -g npm-run-all
# Add to package.json scripts: "start:all": "npm-run-all --parallel dev client:dev"
npm run start:all
```

### Step 6: Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- API Health Check: http://localhost:5000/api/health

## First Time Usage

1. **Register a new account** at http://localhost:3000/register
   - Choose a username (3+ characters)
   - Enter your email
   - Create a password (6+ characters)

2. **Login** with your credentials

3. **Create your first task**
   - Click "New Task" button
   - Fill in the details
   - Click "Create Task"

4. **Explore features**
   - Filter by status/priority
   - Search tasks
   - Edit/delete tasks
   - View statistics

## Troubleshooting

### MongoDB Connection Error
```bash
# Error: connect ECONNREFUSED 127.0.0.1:27017
# Solution: Start MongoDB
mongod

# Or if using MongoDB Atlas, update MONGODB_URI in .env
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/taskmanager
```

### Port Already in Use
```bash
# Error: Port 5000 or 3000 already in use
# Solution: Kill the process or change port
# For macOS/Linux:
lsof -ti:5000 | xargs kill -9
lsof -ti:3000 | xargs kill -9

# Or change PORT in .env and vite.config.js
```

### Module Not Found
```bash
# Error: Cannot find module 'express'
# Solution: Reinstall dependencies
rm -rf node_modules package-lock.json
npm install

cd client
rm -rf node_modules package-lock.json
npm install
```

## Default Credentials for Testing

You can create test accounts or use these sample credentials after registration:

```
Email: test@example.com
Password: test123456
```

## Next Steps

- ✅ Read the full [README.md](README.md) for detailed documentation
- ✅ Check [CONTRIBUTING.md](CONTRIBUTING.md) if you want to contribute
- ✅ Customize the UI in `client/src` folder
- ✅ Add more features to the backend in `routes` and `models` folders
- ✅ Deploy to production (Heroku, Vercel, DigitalOcean, etc.)

## Production Deployment Checklist

Before deploying to production:

- [ ] Change JWT_SECRET to a strong random string
- [ ] Update MONGODB_URI to production database
- [ ] Set NODE_ENV=production
- [ ] Build frontend: `cd client && npm run build`
- [ ] Configure CORS for your domain
- [ ] Set up SSL/HTTPS
- [ ] Configure environment variables on your hosting platform
- [ ] Set up proper logging
- [ ] Configure database backups

## Getting Help

- 📖 Read the [README.md](README.md)
- 🐛 Report issues on GitHub
- 💬 Ask questions in discussions
- 📧 Contact: your.email@example.com

Happy coding! 🎉

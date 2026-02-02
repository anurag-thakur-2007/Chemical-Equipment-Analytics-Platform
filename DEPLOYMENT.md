# 🚀 Deployment Guide

This guide covers deploying your Task Manager App to various platforms.

## Table of Contents
1. [Heroku Deployment](#heroku-deployment)
2. [Vercel + MongoDB Atlas](#vercel--mongodb-atlas)
3. [DigitalOcean](#digitalocean)
4. [Docker Deployment](#docker-deployment)

---

## Heroku Deployment

### Prerequisites
- Heroku account
- Heroku CLI installed

### Steps

1. **Create Heroku App**
```bash
heroku login
heroku create your-task-manager-app
```

2. **Add MongoDB**
```bash
# Option A: Use MongoDB Atlas (Recommended)
# Update MONGODB_URI in Heroku config vars

# Option B: Use Heroku addon
heroku addons:create mongolab:sandbox
```

3. **Set Environment Variables**
```bash
heroku config:set JWT_SECRET=your_random_secret_key_here
heroku config:set NODE_ENV=production
heroku config:set MONGODB_URI=your_mongodb_atlas_uri
```

4. **Create Procfile**
```bash
echo "web: node server.js" > Procfile
```

5. **Build Frontend**
```bash
cd client
npm run build
cd ..
```

6. **Update server.js for Production**
Add this before routes in server.js:
```javascript
// Serve static files in production
if (process.env.NODE_ENV === 'production') {
  app.use(express.static('client/build'));
  
  app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'client', 'build', 'index.html'));
  });
}
```

7. **Deploy**
```bash
git add .
git commit -m "Prepare for Heroku deployment"
git push heroku main
```

8. **Open App**
```bash
heroku open
```

---

## Vercel + MongoDB Atlas

### Backend on Vercel

1. **Create vercel.json**
```json
{
  "version": 2,
  "builds": [
    {
      "src": "server.js",
      "use": "@vercel/node"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "server.js"
    }
  ]
}
```

2. **Deploy Backend**
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
cd your-project
vercel --prod

# Set environment variables in Vercel dashboard
```

### Frontend on Vercel

1. **Deploy Frontend**
```bash
cd client
vercel --prod
```

2. **Update API URL**
Update `client/src/services/api.js`:
```javascript
const API_URL = process.env.NODE_ENV === 'production' 
  ? 'https://your-backend.vercel.app/api'
  : '/api';
```

### MongoDB Atlas Setup

1. Create account at https://www.mongodb.com/cloud/atlas
2. Create a cluster
3. Get connection string
4. Add to environment variables:
```
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/taskmanager
```

---

## DigitalOcean

### Using App Platform

1. **Connect GitHub Repository**
   - Go to DigitalOcean App Platform
   - Connect your GitHub repository

2. **Configure Build**
   - Build Command: `npm install && cd client && npm install && npm run build`
   - Run Command: `npm start`

3. **Environment Variables**
   - Add all variables from .env

4. **Add MongoDB**
   - Use MongoDB Atlas
   - Or create DigitalOcean MongoDB cluster

### Using Droplet (VPS)

1. **Create Droplet**
```bash
# Ubuntu 22.04 recommended
# Connect via SSH
ssh root@your_droplet_ip
```

2. **Install Dependencies**
```bash
# Update system
apt update && apt upgrade -y

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | bash -
apt install -y nodejs

# Install MongoDB
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | tee /etc/apt/sources.list.d/mongodb-org-6.0.list
apt update
apt install -y mongodb-org

# Start MongoDB
systemctl start mongod
systemctl enable mongod

# Install PM2
npm install -g pm2
```

3. **Deploy Application**
```bash
# Clone repository
git clone https://github.com/yourusername/task-manager-app.git
cd task-manager-app

# Install dependencies
npm install
cd client && npm install && npm run build && cd ..

# Create .env file
nano .env
# Add your environment variables

# Start with PM2
pm2 start server.js --name task-manager
pm2 startup
pm2 save
```

4. **Set Up Nginx**
```bash
apt install -y nginx

# Create Nginx configuration
nano /etc/nginx/sites-available/task-manager
```

Add this configuration:
```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

```bash
# Enable site
ln -s /etc/nginx/sites-available/task-manager /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

5. **Set Up SSL with Let's Encrypt**
```bash
apt install -y certbot python3-certbot-nginx
certbot --nginx -d your_domain.com
```

---

## Docker Deployment

### Create Dockerfile
```dockerfile
FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./
COPY client/package*.json ./client/

# Install dependencies
RUN npm install
RUN cd client && npm install

# Copy source code
COPY . .

# Build frontend
RUN cd client && npm run build

EXPOSE 5000

CMD ["npm", "start"]
```

### Create docker-compose.yml
```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "5000:5000"
    environment:
      - NODE_ENV=production
      - MONGODB_URI=mongodb://mongo:27017/taskmanager
      - JWT_SECRET=${JWT_SECRET}
    depends_on:
      - mongo
    restart: unless-stopped

  mongo:
    image: mongo:6
    volumes:
      - mongo-data:/data/db
    restart: unless-stopped

volumes:
  mongo-data:
```

### Deploy with Docker
```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## Environment Variables Reference

Required for all deployments:

```bash
PORT=5000                           # Server port
MONGODB_URI=mongodb://...           # MongoDB connection string
JWT_SECRET=random_secret_key        # JWT signing secret (use strong random string)
NODE_ENV=production                 # Environment mode
```

---

## Post-Deployment Checklist

- [ ] Test all API endpoints
- [ ] Test user registration and login
- [ ] Test task CRUD operations
- [ ] Check error handling
- [ ] Verify environment variables
- [ ] Set up monitoring (optional)
- [ ] Set up automated backups
- [ ] Configure custom domain
- [ ] Set up SSL certificate
- [ ] Update CORS settings if needed

---

## Monitoring & Maintenance

### Health Checks
```bash
# Check if server is running
curl https://your-app.com/api/health

# Response should be:
# {"status":"OK","message":"Server is running"}
```

### Logs
```bash
# Heroku
heroku logs --tail

# PM2
pm2 logs

# Docker
docker-compose logs -f
```

### Database Backups
```bash
# MongoDB backup
mongodump --uri="mongodb+srv://..." --out=/backup/$(date +%Y%m%d)

# Automate with cron (on VPS)
0 2 * * * mongodump --uri="mongodb://..." --out=/backup/$(date +\%Y\%m\%d)
```

---

## Troubleshooting

### Application Crashes
- Check logs for errors
- Verify environment variables
- Ensure MongoDB is accessible
- Check disk space and memory

### Database Connection Issues
- Verify MONGODB_URI is correct
- Check IP whitelist on MongoDB Atlas
- Ensure database user has proper permissions

### CORS Errors
Update CORS configuration in server.js:
```javascript
const corsOptions = {
  origin: process.env.FRONTEND_URL || 'http://localhost:3000',
  credentials: true
};
app.use(cors(corsOptions));
```

---

## Support

For deployment issues:
- Check the logs first
- Review environment variables
- Verify database connectivity
- Check hosting platform documentation
- Open an issue on GitHub

Happy deploying! 🚀

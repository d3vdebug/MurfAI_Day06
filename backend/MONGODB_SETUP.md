# 🗄️ MongoDB Atlas Setup Guide

This guide will help you set up MongoDB Atlas for the Bank Fraud Detection Agent.

## 📋 Prerequisites

- A MongoDB Atlas account (free tier available)
- A MongoDB cluster created

## 🚀 Step 1: Create MongoDB Atlas Account & Cluster

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Sign up for a free account
3. Create a new project
4. Build a new cluster (free tier M0 is sufficient)
5. Choose your preferred cloud provider and region

## 🔐 Step 2: Configure Database Access

1. In the Atlas dashboard, go to **"Database Access"** under Security
2. Click **"Add New Database User"**
3. Choose **"Password"** authentication
4. Create a username and strong password
5. Select **"Atlas admin"** role (or create custom role with read/write permissions)

## 🌐 Step 3: Configure Network Access

1. Go to **"Network Access"** under Security
2. Click **"Add IP Address"**
3. Choose **"Allow access from anywhere"** (0.0.0.0/0) for development
   - ⚠️ **Security Note**: In production, specify exact IP addresses

## 🔗 Step 4: Get Connection String

1. Go to your cluster dashboard
2. Click **"Connect"** button
3. Choose **"Connect your application"**
4. Select **"Python"** and version **"3.6 or later"**
5. Copy the connection string

Your connection string will look like:
```
mongodb+srv://<username>:<password>@<cluster-url>/?retryWrites=true&w=majority
```

## ⚙️ Step 5: Configure Environment Variables

1. Open `backend/.env.local`
2. Update the MongoDB configuration:

```bash
# MongoDB Configuration
MONGODB_URI=mongodb+srv://your-username:your-password@your-cluster.mongodb.net/?retryWrites=true&w=majority
MONGODB_DB_NAME=fraud_detection_db
MONGODB_COLLECTION=fraud_cases
```

**Important**: Replace `your-username`, `your-password`, and `your-cluster` with your actual values.

## 📦 Step 6: Install Dependencies

Run this command in the `backend` directory:

```bash
pip install pymongo>=4.6.0
```

Or if using the project's dependency management:

```bash
# Install all dependencies
pip install -e .
```

## ✅ Step 7: Test the Connection

The application will automatically:
1. Connect to MongoDB Atlas on startup
2. Ping the database to verify connection
3. Seed sample data if the collection is empty
4. Display connection status in logs

Look for these log messages:
- ✅ Connected to MongoDB Atlas successfully
- ✅ Database seeded with X sample records (if first run)

## 🔍 Database Structure

The MongoDB collection will be structured as follows:

```json
{
  "_id": ObjectId("..."),
  "userName": "John",
  "securityIdentifier": "12345",
  "cardEnding": "4242",
  "transactionName": "ABC Industry",
  "transactionAmount": "$450.00",
  "transactionTime": "2:30 AM EST",
  "transactionSource": "alibaba.com",
  "case_status": "pending_review",
  "notes": "Automated flag: High value transaction.",
  "updated_at": ISODate("...")
}
```

## 🛠️ Troubleshooting

### Connection Failed
- Verify your connection string is correct
- Check that your IP address is allowed in Network Access
- Ensure your database user has proper permissions

### Authentication Error
- Double-check username and password
- Verify the user exists in Database Access
- Ensure the user has appropriate roles

### Database Not Found
- Confirm the database name in your connection string
- Check that you have access to the specified database

## 🔒 Security Best Practices

1. **Never commit `.env.local`** to version control
2. **Use strong passwords** for database users
3. **Limit IP access** in production
4. **Use environment variables** for all sensitive configuration
5. **Enable SSL/TLS** for production connections
6. **Regular backup** your database

## 📊 Monitoring

Monitor your MongoDB Atlas usage:
- Database metrics in Atlas dashboard
- Connection pool status
- Query performance
- Storage usage

## 🎯 Next Steps

Once MongoDB is configured, your fraud detection agent will:
- Store cases in the cloud
- Support real-time database queries
- Handle concurrent access
- Provide better scalability than local JSON files

## 🆘 Need Help?

If you encounter issues:
1. Check MongoDB Atlas status page
2. Review Atlas documentation
3. Verify all configuration steps
4. Test connection string in MongoDB Compass

---

**Happy Banking! 🏦💼**
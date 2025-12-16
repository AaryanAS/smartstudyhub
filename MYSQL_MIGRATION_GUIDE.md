# Smart Study Hub - MySQL (XAMPP) Migration Guide

## 🎯 Overview

This guide will help you migrate Smart Study Hub from SQLite to MySQL database on XAMPP server.

---

## ✅ Prerequisites

1. **XAMPP installed** with MySQL/MariaDB
2. **XAMPP Control Panel** running
3. **MySQL service started** in XAMPP
4. **Python 3.8+** installed
5. **pip** package manager

---

## 🚀 Quick Start (Automated)

### **Option 1: One-Click Setup**

Simply double-click: `setup_mysql.bat`

This will:

- ✅ Install MySQL connector
- ✅ Guide you through database creation
- ✅ Migrate existing data (if any)
- ✅ Configure the application

---

## 📋 Manual Setup (Step-by-Step)

### **Step 1: Start XAMPP MySQL**

1. Open **XAMPP Control Panel**
2. Click **Start** next to **MySQL** (or **MariaDB**)
3. Wait until it shows "Running"

![XAMPP Control Panel](https://via.placeholder.com/400x100?text=MySQL+Running)

---

### **Step 2: Install MySQL Connector**

```bash
pip install mysql-connector-python
```

---

### **Step 3: Create Database**

#### **Method A: Using phpMyAdmin (Recommended)**

1. Open browser and go to: http://localhost/phpmyadmin

2. Click **"Import"** tab at the top

3. Click **"Choose File"** and select:

   ```
   c:\Users\Aaryan A S\Desktop\SmartStudyHub\database\mysql_schema.sql
   ```

4. Click **"Go"** button at bottom

5. You should see: ✅ **"Import has been successfully finished"**

6. Click **"Databases"** tab - you should see **smartstudyhub** database

#### **Method B: Using MySQL Command Line**

```bash
cd c:\Users\Aaryan A S\Desktop\SmartStudyHub
mysql -u root -p < database\mysql_schema.sql
```

**Note**: XAMPP's default MySQL password is **empty** (just press Enter)

---

### **Step 4: Verify Database Creation**

1. Go to phpMyAdmin: http://localhost/phpmyadmin
2. Click on **"smartstudyhub"** database (left sidebar)
3. You should see **6 tables**:
   - ✅ users
   - ✅ study_materials
   - ✅ quizzes
   - ✅ discussions
   - ✅ discussion_replies
   - ✅ career_guidance

---

### **Step 5: Migrate Existing Data (Optional)**

If you have existing data in SQLite, migrate it:

```bash
python migrate_to_mysql.py
```

This will copy all data from SQLite to MySQL.

**Note**: If you don't have existing data, skip this step - sample data is already in MySQL!

---

### **Step 6: Configure Application**

The application is already configured to use MySQL by default!

**Configuration file**: `db_config.py`

Default settings:

```python
MYSQL_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': '',  # XAMPP default: empty
    'database': 'smartstudyhub',
}
```

#### **If You Changed MySQL Password**:

Edit `db_config.py`:

```python
'password': 'your_password_here',
```

**OR** set environment variable:

```bash
set DB_PASSWORD=your_password_here
```

---

### **Step 7: Start Application**

#### **Production Server (Recommended)**:

```bash
python production_server.py
```

Access: http://localhost:8080

#### **Development Server**:

```bash
python app.py
```

Access: http://localhost:5000

---

## 🔍 Verification

### **Check Database Connection**

When you start the app, you should see:

```
✓ MySQL connection pool initialized
✓ Using MySQL database - tables should be created via mysql_schema.sql
```

### **Check Admin Login**

1. Go to: http://localhost:8080/admin
2. Login with:

   - Email: `admin@smartstudyhub.com`
   - Password: `admin123`

3. You should see the admin dashboard!

### **Check Data in phpMyAdmin**

1. Go to: http://localhost/phpmyadmin
2. Click **"smartstudyhub"** database
3. Click on **"users"** table
4. Click **"Browse"** - you should see admin user and sample users
5. Repeat for other tables to verify sample data

---

## 🎛️ Database Configuration Options

### **Environment Variables**

You can configure database settings using environment variables:

| Variable      | Default         | Description                         |
| ------------- | --------------- | ----------------------------------- |
| `DB_TYPE`     | `mysql`         | Database type (`mysql` or `sqlite`) |
| `DB_HOST`     | `localhost`     | MySQL server host                   |
| `DB_PORT`     | `3306`          | MySQL server port                   |
| `DB_USER`     | `root`          | MySQL username                      |
| `DB_PASSWORD` | ``              | MySQL password (empty for XAMPP)    |
| `DB_NAME`     | `smartstudyhub` | Database name                       |

**Example**: Set different database name

```bash
set DB_NAME=my_study_hub
python app.py
```

---

## 🔧 Troubleshooting

### **Problem 1: "MySQL connection failed"**

**Solution**:

1. Check XAMPP Control Panel - MySQL should be "Running"
2. Try accessing phpMyAdmin: http://localhost/phpmyadmin
3. If phpMyAdmin doesn't work, restart MySQL in XAMPP
4. Check if port 3306 is free: `netstat -ano | findstr :3306`

---

### **Problem 2: "Access denied for user 'root'"**

**Solution**:

1. XAMPP default password is **empty**
2. If you set a password, update `db_config.py`:
   ```python
   'password': 'your_password',
   ```
3. Or set environment variable: `set DB_PASSWORD=your_password`

---

### **Problem 3: "Unknown database 'smartstudyhub'"**

**Solution**:

1. Database wasn't created. Go to phpMyAdmin
2. Import `database/mysql_schema.sql`
3. Or manually create:
   - Click "New" in phpMyAdmin
   - Database name: `smartstudyhub`
   - Collation: `utf8mb4_unicode_ci`
   - Then import the SQL file

---

### **Problem 4: Tables are empty / No sample data**

**Solution**:

1. Re-import `database/mysql_schema.sql` - it includes sample data
2. Or manually insert data using phpMyAdmin "Insert" tab
3. Or run migration script: `python migrate_to_mysql.py`

---

### **Problem 5: Port 3306 already in use**

**Solution**:

1. Another MySQL is running. Stop it.
2. Or change MySQL port in XAMPP:
   - Edit `c:\xampp\mysql\bin\my.ini`
   - Change `port=3306` to `port=3307`
   - Restart MySQL
   - Update `db_config.py`: `'port': 3307`

---

### **Problem 6: Want to switch back to SQLite**

**Solution**:
Edit `db_config.py`, line 9:

```python
DB_TYPE = os.environ.get('DB_TYPE', 'sqlite')  # Change to sqlite
```

Or set environment variable:

```bash
set DB_TYPE=sqlite
python app.py
```

---

## 📊 Database Comparison

| Feature              | SQLite                  | MySQL (XAMPP)                |
| -------------------- | ----------------------- | ---------------------------- |
| **Setup**            | ✅ Automatic            | ⚙️ Manual (one-time)         |
| **Performance**      | 🟡 Good for single user | ✅ Better for multiple users |
| **Concurrent Users** | ❌ Limited              | ✅ Excellent                 |
| **GUI Management**   | ❌ No built-in          | ✅ phpMyAdmin                |
| **Backup**           | 🗄️ Copy .db file        | 🗄️ Export via phpMyAdmin     |
| **Production Ready** | ❌ No                   | ✅ Yes                       |
| **Hosting**          | 🟡 Limited options      | ✅ Widely supported          |

---

## 🔒 Security Recommendations

### **Before Going Live**:

1. **Change MySQL root password**:

   ```sql
   -- In phpMyAdmin SQL tab:
   ALTER USER 'root'@'localhost' IDENTIFIED BY 'strong_password';
   ```

   Then update `db_config.py`

2. **Change admin password**:

   - Login to admin panel
   - Change default password from `admin123`

3. **Change Flask secret key**:
   Edit `app.py`:

   ```python
   app.secret_key = 'generate-a-random-string-here'
   ```

4. **Disable phpMyAdmin remote access** (XAMPP setting)

5. **Enable MySQL authentication** in XAMPP

---

## 💾 Backup & Restore

### **Backup Database**

#### **Method 1: phpMyAdmin**

1. Go to: http://localhost/phpmyadmin
2. Click **"smartstudyhub"** database
3. Click **"Export"** tab
4. Select **"Quick"** export method
5. Format: **SQL**
6. Click **"Go"**
7. Save the `.sql` file

#### **Method 2: Command Line**

```bash
mysqldump -u root -p smartstudyhub > backup.sql
```

### **Restore Database**

#### **Method 1: phpMyAdmin**

1. Go to phpMyAdmin
2. Click **"smartstudyhub"** database
3. Click **"Import"** tab
4. Choose your backup `.sql` file
5. Click **"Go"**

#### **Method 2: Command Line**

```bash
mysql -u root -p smartstudyhub < backup.sql
```

---

## 📈 Performance Optimization

### **For Production**:

1. **Enable MySQL query cache** (edit `my.ini`):

   ```ini
   query_cache_type = 1
   query_cache_size = 32M
   ```

2. **Increase connection pool size** (edit `db_config.py`):

   ```python
   POOL_SIZE = 10  # Increase from 5
   ```

3. **Add database indexes** (already included in schema):
   - User email/username indexes
   - Grade/subject indexes for materials
   - Discussion indexes for faster queries

---

## 🌐 Accessing from Other Devices

### **On Local Network**:

1. Find your computer's IP address:

   ```bash
   ipconfig
   ```

   Look for **"IPv4 Address"** (e.g., 192.168.1.100)

2. Update MySQL configuration to allow remote connections:

   - Edit `c:\xampp\mysql\bin\my.ini`
   - Find `bind-address=127.0.0.1`
   - Change to `bind-address=0.0.0.0`
   - Restart MySQL

3. Grant MySQL access:

   ```sql
   -- In phpMyAdmin SQL tab:
   GRANT ALL PRIVILEGES ON smartstudyhub.* TO 'root'@'%' IDENTIFIED BY '';
   FLUSH PRIVILEGES;
   ```

4. Start production server:

   ```bash
   python production_server.py
   ```

5. Access from other devices:
   ```
   http://YOUR_IP_ADDRESS:8080
   ```
   Example: `http://192.168.1.100:8080`

---

## 📚 Additional Resources

### **Files Created for MySQL Migration**:

1. **`db_config.py`** - Database configuration
2. **`database/mysql_schema.sql`** - MySQL database schema
3. **`migrate_to_mysql.py`** - Data migration script
4. **`setup_mysql.bat`** - Automated setup script
5. **`MYSQL_MIGRATION_GUIDE.md`** - This guide

### **Useful Links**:

- phpMyAdmin: http://localhost/phpmyadmin
- XAMPP Documentation: https://www.apachefriends.org/docs/
- MySQL Documentation: https://dev.mysql.com/doc/

---

## ✅ Migration Checklist

- [ ] XAMPP installed and MySQL running
- [ ] MySQL connector installed (`pip install mysql-connector-python`)
- [ ] Database created via phpMyAdmin or command line
- [ ] Tables visible in phpMyAdmin (6 tables)
- [ ] Sample data visible in tables
- [ ] Existing data migrated (if applicable)
- [ ] Application starts without errors
- [ ] Admin login works
- [ ] Can view study materials, quizzes, etc.
- [ ] Can create new discussions/materials
- [ ] Changed default passwords (admin + MySQL)

---

## 🎉 Success!

Your Smart Study Hub is now running on **MySQL (XAMPP)**!

**Access Points**:

- **Application**: http://localhost:8080
- **Admin Panel**: http://localhost:8080/admin
- **Database**: http://localhost/phpmyadmin

**Admin Credentials**:

- Email: `admin@smartstudyhub.com`
- Password: `admin123` (⚠️ Change this!)

---

## 💬 Need Help?

If you encounter any issues not covered in this guide:

1. Check XAMPP Control Panel - MySQL should be green/running
2. Check phpMyAdmin is accessible
3. Review error messages in terminal
4. Check `db_config.py` settings match your XAMPP configuration

---

**Happy Teaching! 🎓📚**

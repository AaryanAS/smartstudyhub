# Configuration file for Smart Study Hub

# This file demonstrates configuration management
# In production, use environment variables instead

class Config:
    """Base configuration"""
    SECRET_KEY = 'your-secret-key-change-in-production'
    DEBUG = False
    TESTING = False
    DATABASE_URI = 'database/smartstudyhub.db'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    
class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # Use environment variables in production
    # SECRET_KEY = os.environ.get('SECRET_KEY')
    
class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DATABASE_URI = 'database/test.db'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

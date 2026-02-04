"""
Configuration settings for the application
"""
import os
from datetime import timedelta


class Config:
    """Base configuration class"""
    
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Flask settings
    DEBUG = False
    TESTING = False
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    
    # Company information
    COMPANY_NAME = "Test Company"
    COMPANY_TAGLINE = "Connecting Top IT Talent with Leading Organizations"
    COMPANY_EMAIL = "info@testcompany.com"
    COMPANY_PHONE = "+1 (555) 123-4567"
    COMPANY_ADDRESS = "123 Business Avenue, Tech City, TC 12345"
    
    # Social media
    LINKEDIN_URL = "https://linkedin.com/company/testcompany"
    TWITTER_URL = "https://twitter.com/testcompany"
    FACEBOOK_URL = "https://facebook.com/testcompany"


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

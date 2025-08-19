from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Campaign(db.Model):
    __tablename__ = 'campaigns'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    campaign_type = db.Column(db.String(50))  # email, social, video, mixed
    status = db.Column(db.String(50), default='draft')  # draft, active, paused, completed
    target_audience = db.Column(db.Text)  # JSON string
    cultural_context = db.Column(db.Text)  # JSON string
    start_date = db.Column(db.DateTime)
    end_date = db.Column(db.DateTime)
    budget = db.Column(db.Numeric(10, 2))
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    social_posts = db.relationship('SocialPost', backref='campaign', lazy=True)
    email_campaigns = db.relationship('EmailCampaign', backref='campaign', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'campaign_type': self.campaign_type,
            'status': self.status,
            'target_audience': json.loads(self.target_audience) if self.target_audience else {},
            'cultural_context': json.loads(self.cultural_context) if self.cultural_context else {},
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'budget': float(self.budget) if self.budget else 0,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    first_name = db.Column(db.String(100))
    last_name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    country_of_origin = db.Column(db.String(100))
    current_location = db.Column(db.String(100))
    language_preference = db.Column(db.String(10))
    cultural_preferences = db.Column(db.Text)  # JSON string
    acquisition_source = db.Column(db.String(100))
    customer_lifetime_value = db.Column(db.Numeric(10, 2))
    engagement_score = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone': self.phone,
            'country_of_origin': self.country_of_origin,
            'current_location': self.current_location,
            'language_preference': self.language_preference,
            'cultural_preferences': json.loads(self.cultural_preferences) if self.cultural_preferences else {},
            'acquisition_source': self.acquisition_source,
            'customer_lifetime_value': float(self.customer_lifetime_value) if self.customer_lifetime_value else 0,
            'engagement_score': self.engagement_score,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class Content(db.Model):
    __tablename__ = 'content'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    content_type = db.Column(db.String(50))  # text, image, video, email_template
    content_data = db.Column(db.Text)  # JSON string
    language = db.Column(db.String(10))
    cultural_tags = db.Column(db.Text)  # JSON string
    performance_score = db.Column(db.Numeric(5, 2))
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content_type': self.content_type,
            'content_data': json.loads(self.content_data) if self.content_data else {},
            'language': self.language,
            'cultural_tags': json.loads(self.cultural_tags) if self.cultural_tags else [],
            'performance_score': float(self.performance_score) if self.performance_score else 0,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class SocialPost(db.Model):
    __tablename__ = 'social_posts'
    
    id = db.Column(db.Integer, primary_key=True)
    campaign_id = db.Column(db.Integer, db.ForeignKey('campaigns.id'))
    content_id = db.Column(db.Integer, db.ForeignKey('content.id'))
    platform = db.Column(db.String(50))  # facebook, instagram, tiktok, linkedin, twitter
    post_text = db.Column(db.Text)
    media_urls = db.Column(db.Text)  # JSON string
    scheduled_time = db.Column(db.DateTime)
    posted_time = db.Column(db.DateTime)
    status = db.Column(db.String(50))  # scheduled, posted, failed
    platform_post_id = db.Column(db.String(255))
    engagement_metrics = db.Column(db.Text)  # JSON string
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'campaign_id': self.campaign_id,
            'content_id': self.content_id,
            'platform': self.platform,
            'post_text': self.post_text,
            'media_urls': json.loads(self.media_urls) if self.media_urls else [],
            'scheduled_time': self.scheduled_time.isoformat() if self.scheduled_time else None,
            'posted_time': self.posted_time.isoformat() if self.posted_time else None,
            'status': self.status,
            'platform_post_id': self.platform_post_id,
            'engagement_metrics': json.loads(self.engagement_metrics) if self.engagement_metrics else {},
            'created_at': self.created_at.isoformat()
        }

class EmailCampaign(db.Model):
    __tablename__ = 'email_campaigns'
    
    id = db.Column(db.Integer, primary_key=True)
    campaign_id = db.Column(db.Integer, db.ForeignKey('campaigns.id'))
    subject_line = db.Column(db.String(255))
    email_content = db.Column(db.Text)
    template_id = db.Column(db.Integer)
    recipient_segments = db.Column(db.Text)  # JSON string
    send_time = db.Column(db.DateTime)
    status = db.Column(db.String(50))  # draft, scheduled, sending, sent, failed
    open_rate = db.Column(db.Numeric(5, 4))
    click_rate = db.Column(db.Numeric(5, 4))
    conversion_rate = db.Column(db.Numeric(5, 4))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'campaign_id': self.campaign_id,
            'subject_line': self.subject_line,
            'email_content': self.email_content,
            'template_id': self.template_id,
            'recipient_segments': json.loads(self.recipient_segments) if self.recipient_segments else [],
            'send_time': self.send_time.isoformat() if self.send_time else None,
            'status': self.status,
            'open_rate': float(self.open_rate) if self.open_rate else 0,
            'click_rate': float(self.click_rate) if self.click_rate else 0,
            'conversion_rate': float(self.conversion_rate) if self.conversion_rate else 0,
            'created_at': self.created_at.isoformat()
        }

class AnalyticsEvent(db.Model):
    __tablename__ = 'analytics_events'
    
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'))
    event_type = db.Column(db.String(100))
    event_data = db.Column(db.Text)  # JSON string
    platform = db.Column(db.String(50))
    campaign_id = db.Column(db.Integer, db.ForeignKey('campaigns.id'))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'customer_id': self.customer_id,
            'event_type': self.event_type,
            'event_data': json.loads(self.event_data) if self.event_data else {},
            'platform': self.platform,
            'campaign_id': self.campaign_id,
            'timestamp': self.timestamp.isoformat()
        }

class AutomationRule(db.Model):
    __tablename__ = 'automation_rules'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    trigger_conditions = db.Column(db.Text)  # JSON string
    actions = db.Column(db.Text)  # JSON string
    cultural_filters = db.Column(db.Text)  # JSON string
    is_active = db.Column(db.Boolean, default=True)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'trigger_conditions': json.loads(self.trigger_conditions) if self.trigger_conditions else {},
            'actions': json.loads(self.actions) if self.actions else [],
            'cultural_filters': json.loads(self.cultural_filters) if self.cultural_filters else {},
            'is_active': self.is_active,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat()
        }


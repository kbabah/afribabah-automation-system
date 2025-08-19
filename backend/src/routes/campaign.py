from flask import Blueprint, request, jsonify
from src.models.campaign import db, Campaign, Customer, Content, SocialPost, EmailCampaign, AnalyticsEvent, AutomationRule
from src.models.user import User
import json
from datetime import datetime

campaign_bp = Blueprint('campaign', __name__)

# Campaign Management Routes
@campaign_bp.route('/campaigns', methods=['GET'])
def get_campaigns():
    """Get all campaigns with optional filtering"""
    try:
        status = request.args.get('status')
        campaign_type = request.args.get('type')
        
        query = Campaign.query
        
        if status:
            query = query.filter(Campaign.status == status)
        if campaign_type:
            query = query.filter(Campaign.campaign_type == campaign_type)
            
        campaigns = query.all()
        return jsonify({
            'success': True,
            'campaigns': [campaign.to_dict() for campaign in campaigns]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/campaigns', methods=['POST'])
def create_campaign():
    """Create a new campaign"""
    try:
        data = request.get_json()
        
        campaign = Campaign(
            name=data.get('name'),
            description=data.get('description'),
            campaign_type=data.get('campaign_type'),
            target_audience=json.dumps(data.get('target_audience', {})),
            cultural_context=json.dumps(data.get('cultural_context', {})),
            start_date=datetime.fromisoformat(data.get('start_date')) if data.get('start_date') else None,
            end_date=datetime.fromisoformat(data.get('end_date')) if data.get('end_date') else None,
            budget=data.get('budget'),
            created_by=data.get('created_by', 1)  # Default to user 1 for now
        )
        
        db.session.add(campaign)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'campaign': campaign.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/campaigns/<int:campaign_id>', methods=['GET'])
def get_campaign(campaign_id):
    """Get a specific campaign"""
    try:
        campaign = Campaign.query.get_or_404(campaign_id)
        return jsonify({
            'success': True,
            'campaign': campaign.to_dict()
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/campaigns/<int:campaign_id>', methods=['PUT'])
def update_campaign(campaign_id):
    """Update a campaign"""
    try:
        campaign = Campaign.query.get_or_404(campaign_id)
        data = request.get_json()
        
        if 'name' in data:
            campaign.name = data['name']
        if 'description' in data:
            campaign.description = data['description']
        if 'status' in data:
            campaign.status = data['status']
        if 'target_audience' in data:
            campaign.target_audience = json.dumps(data['target_audience'])
        if 'cultural_context' in data:
            campaign.cultural_context = json.dumps(data['cultural_context'])
        if 'budget' in data:
            campaign.budget = data['budget']
            
        campaign.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'campaign': campaign.to_dict()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/campaigns/<int:campaign_id>/start', methods=['POST'])
def start_campaign(campaign_id):
    """Start a campaign"""
    try:
        campaign = Campaign.query.get_or_404(campaign_id)
        campaign.status = 'active'
        campaign.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Campaign started successfully',
            'campaign': campaign.to_dict()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# Customer Management Routes
@campaign_bp.route('/customers', methods=['GET'])
def get_customers():
    """Get all customers with optional filtering"""
    try:
        country = request.args.get('country')
        language = request.args.get('language')
        
        query = Customer.query
        
        if country:
            query = query.filter(Customer.country_of_origin == country)
        if language:
            query = query.filter(Customer.language_preference == language)
            
        customers = query.all()
        return jsonify({
            'success': True,
            'customers': [customer.to_dict() for customer in customers]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/customers', methods=['POST'])
def create_customer():
    """Create a new customer"""
    try:
        data = request.get_json()
        
        customer = Customer(
            email=data.get('email'),
            first_name=data.get('first_name'),
            last_name=data.get('last_name'),
            phone=data.get('phone'),
            country_of_origin=data.get('country_of_origin'),
            current_location=data.get('current_location'),
            language_preference=data.get('language_preference'),
            cultural_preferences=json.dumps(data.get('cultural_preferences', {})),
            acquisition_source=data.get('acquisition_source')
        )
        
        db.session.add(customer)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'customer': customer.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# Social Media Routes
@campaign_bp.route('/social/posts', methods=['GET'])
def get_social_posts():
    """Get all social media posts"""
    try:
        platform = request.args.get('platform')
        status = request.args.get('status')
        
        query = SocialPost.query
        
        if platform:
            query = query.filter(SocialPost.platform == platform)
        if status:
            query = query.filter(SocialPost.status == status)
            
        posts = query.all()
        return jsonify({
            'success': True,
            'posts': [post.to_dict() for post in posts]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/social/posts', methods=['POST'])
def create_social_post():
    """Create a new social media post"""
    try:
        data = request.get_json()
        
        post = SocialPost(
            campaign_id=data.get('campaign_id'),
            content_id=data.get('content_id'),
            platform=data.get('platform'),
            post_text=data.get('post_text'),
            media_urls=json.dumps(data.get('media_urls', [])),
            scheduled_time=datetime.fromisoformat(data.get('scheduled_time')) if data.get('scheduled_time') else None,
            status='scheduled'
        )
        
        db.session.add(post)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'post': post.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# Email Marketing Routes
@campaign_bp.route('/email/campaigns', methods=['GET'])
def get_email_campaigns():
    """Get all email campaigns"""
    try:
        status = request.args.get('status')
        
        query = EmailCampaign.query
        
        if status:
            query = query.filter(EmailCampaign.status == status)
            
        email_campaigns = query.all()
        return jsonify({
            'success': True,
            'email_campaigns': [campaign.to_dict() for campaign in email_campaigns]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/email/campaigns', methods=['POST'])
def create_email_campaign():
    """Create a new email campaign"""
    try:
        data = request.get_json()
        
        email_campaign = EmailCampaign(
            campaign_id=data.get('campaign_id'),
            subject_line=data.get('subject_line'),
            email_content=data.get('email_content'),
            recipient_segments=json.dumps(data.get('recipient_segments', [])),
            send_time=datetime.fromisoformat(data.get('send_time')) if data.get('send_time') else None,
            status='draft'
        )
        
        db.session.add(email_campaign)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'email_campaign': email_campaign.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# Content Management Routes
@campaign_bp.route('/content', methods=['GET'])
def get_content():
    """Get all content"""
    try:
        content_type = request.args.get('type')
        language = request.args.get('language')
        
        query = Content.query
        
        if content_type:
            query = query.filter(Content.content_type == content_type)
        if language:
            query = query.filter(Content.language == language)
            
        content_items = query.all()
        return jsonify({
            'success': True,
            'content': [item.to_dict() for item in content_items]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/content', methods=['POST'])
def create_content():
    """Create new content"""
    try:
        data = request.get_json()
        
        content = Content(
            title=data.get('title'),
            content_type=data.get('content_type'),
            content_data=json.dumps(data.get('content_data', {})),
            language=data.get('language'),
            cultural_tags=json.dumps(data.get('cultural_tags', [])),
            created_by=data.get('created_by', 1)
        )
        
        db.session.add(content)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'content': content.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# Analytics Routes
@campaign_bp.route('/analytics/dashboard', methods=['GET'])
def get_dashboard_analytics():
    """Get dashboard analytics"""
    try:
        # Get basic counts
        total_campaigns = Campaign.query.count()
        active_campaigns = Campaign.query.filter(Campaign.status == 'active').count()
        total_customers = Customer.query.count()
        total_posts = SocialPost.query.count()
        
        # Get recent activity
        recent_events = AnalyticsEvent.query.order_by(AnalyticsEvent.timestamp.desc()).limit(10).all()
        
        return jsonify({
            'success': True,
            'analytics': {
                'total_campaigns': total_campaigns,
                'active_campaigns': active_campaigns,
                'total_customers': total_customers,
                'total_posts': total_posts,
                'recent_events': [event.to_dict() for event in recent_events]
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Automation Rules Routes
@campaign_bp.route('/automation/rules', methods=['GET'])
def get_automation_rules():
    """Get all automation rules"""
    try:
        rules = AutomationRule.query.filter(AutomationRule.is_active == True).all()
        return jsonify({
            'success': True,
            'rules': [rule.to_dict() for rule in rules]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@campaign_bp.route('/automation/rules', methods=['POST'])
def create_automation_rule():
    """Create a new automation rule"""
    try:
        data = request.get_json()
        
        rule = AutomationRule(
            name=data.get('name'),
            trigger_conditions=json.dumps(data.get('trigger_conditions', {})),
            actions=json.dumps(data.get('actions', [])),
            cultural_filters=json.dumps(data.get('cultural_filters', {})),
            created_by=data.get('created_by', 1)
        )
        
        db.session.add(rule)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'rule': rule.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

# AI Content Generation Route
@campaign_bp.route('/content/generate', methods=['POST'])
def generate_content():
    """Generate content using AI"""
    try:
        data = request.get_json()
        content_type = data.get('content_type', 'social_post')
        cultural_context = data.get('cultural_context', {})
        language = data.get('language', 'fr')
        platform = data.get('platform', 'facebook')
        
        # This would integrate with OpenAI API for actual content generation
        # For now, return a mock response
        generated_content = {
            'title': f"Generated {content_type} for {platform}",
            'content': f"This is AI-generated content for {platform} in {language} with cultural context: {cultural_context}",
            'hashtags': ['#AFRIBABAH', '#AuthenticAfrican', '#CulturalPride'],
            'cultural_score': 0.85
        }
        
        return jsonify({
            'success': True,
            'generated_content': generated_content
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


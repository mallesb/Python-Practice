"""
WTForms for the application
"""
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class ContactForm(FlaskForm):
    """Contact form for the contact page"""
    
    name = StringField('Name', 
                       validators=[DataRequired(), Length(min=2, max=100)],
                       render_kw={"placeholder": "Your Name"})
    
    email = StringField('Email', 
                        validators=[DataRequired(), Email()],
                        render_kw={"placeholder": "your.email@example.com"})
    
    subject = StringField('Subject', 
                         validators=[DataRequired(), Length(min=5, max=200)],
                         render_kw={"placeholder": "Subject"})
    
    message = TextAreaField('Message', 
                           validators=[DataRequired(), Length(min=10, max=1000)],
                           render_kw={"placeholder": "Your message...", "rows": 6})
    
    submit = SubmitField('Send Message')

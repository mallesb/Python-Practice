"""
Application routes and view functions
"""
from flask import Blueprint, render_template, request, flash, redirect, url_for
from app.forms import ContactForm

main = Blueprint('main', __name__)


@main.route('/')
@main.route('/home')
def home():
    """Render the home page"""
    return render_template('index.html', title='Home')


@main.route('/about')
def about():
    """Render the about us page"""
    return render_template('about.html', title='About Us')


@main.route('/services')
def services():
    """Render the services page"""
    return render_template('services.html', title='Our Services')


@main.route('/contact', methods=['GET', 'POST'])
def contact():
    """Render the contact page and handle form submission"""
    form = ContactForm()
    
    if form.validate_on_submit():
        # In a real application, you would send an email or save to database
        name = form.name.data
        email = form.email.data
        subject = form.subject.data
        message = form.message.data
        
        # For demonstration, we'll just flash a success message
        flash(f'Thank you {name}! Your message has been received. We will contact you at {email} soon.', 'success')
        return redirect(url_for('main.contact'))
    
    return render_template('contact.html', title='Contact Us', form=form)


@main.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@main.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

@main.route('/careers')
def careers():
    """Render the careers page"""
    return render_template('careers.html', title='Careers')


@main.route('/new-page')
def new_page():
    return render_template('new_page.html')

@main.route('/free-trial')
def free_trial():
    """Render the free trial page"""
    return render_template('free_trial.html', title='Free Trial')
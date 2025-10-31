# Django Subscription Form


## Installation

1. **Clone or navigate to the project directory**

2. **Create a virtual environment**

3. **Activate the virtual environment**

4. **Install Requirements.txt**


## Running the Application

1. **Apply database migrations(Even though database is not used still needed for sessions)**

2. **Run the development server**

3. **Access the application**


## Form Fields

The subscription form includes the following fields:

- **First Name** - Text input (minimum 2 characters, letters only)
- **Last Name** - Text input (minimum 2 characters, letters only)
- **Country** - Dropdown selection
- **Phone Number** - Country code + phone number (7-15 digits)
- **Email** - Valid email address required
- **Experience Level** - Dropdown selection (Beginner, Intermediate, Advanced, Expert)
- **Terms Acceptance** - Checkbox for Privacy Policy and Terms

## Validation

### Client-Side Validation (jQuery)
- Real-time validation on form submission
- Field-specific error messages
- Automatic scroll to first error

### Server-Side Validation (Django)
- XSS prevention with input sanitization
- Email format validation
- Phone number format validation
- Required field checks
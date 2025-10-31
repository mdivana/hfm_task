$(document).ready(function(){
  $('#mobileMenuToggle').on('click', function(){
    $(this).toggleClass('active');
    $('#navContainer').toggleClass('active');
  });

  $(document).on('click', function(e){
    if(!$(e.target).closest('.header').length) {
      $('#mobileMenuToggle').removeClass('active');
      $('#navContainer').removeClass('active');
    }
  });

  // Country codes dict
  const countryCodes = {
    'US': '+1',
    'GB': '+44',
    'IN': '+91'
  };


  $('#country').on('change', function(){
    const selectedCountry = $(this).val();
    const countryCode = countryCodes[selectedCountry] || '';
    $('#countryCode').val(countryCode);

    if(selectedCountry) {
      $('#countryError').text('');
      $('.form-input-wrapper.country').removeClass('has-error');
    }
  });

  $('#firstName').on('input', function(){
    if($(this).val().trim()) {
      $('#firstNameError').text('');
      $(this).closest('.form-input-wrapper').removeClass('has-error');
    }
  });

  $('#lastName').on('input', function(){
    if($(this).val().trim()) {
      $('#lastNameError').text('');
      $(this).closest('.form-input-wrapper').removeClass('has-error');
    }
  });

  $('#email').on('input', function(){
    if($(this).val().trim()) {
      $('#emailError').text('');
      $(this).closest('.form-input-wrapper').removeClass('has-error');
    }
  });

  $('#phone').on('input', function(){
    if($(this).val().trim()) {
      $('#phoneError').text('');
      $('.phone-input-group').find('.form-input-wrapper').removeClass('has-error');
    }
  });

  $('#experience').on('change', function(){
    if($(this).val()) {
      $('#experienceError').text('');
      $(this).closest('.form-input-wrapper').removeClass('has-error');
    }
  });

  $('#termsAccepted').on('change', function(){
    if($(this).is(':checked')) {
      $('#termsError').text('');
    }
  });

  $('#subscriptionForm').on('submit', function(e){
    e.preventDefault();
    let isValid = true;

    $('.error-message').text('');
    $('.form-input-wrapper').removeClass('has-error');

    const firstName = $('#firstName').val().trim();
    if(!firstName) {
      $('#firstNameError').text('First name is required');
      $('#firstName').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    } else if(firstName.length < 2) {
      $('#firstNameError').text('First name must be at least 2 characters');
      $('#firstName').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    } else if(!/^[a-zA-Z\s'-]+$/.test(firstName)) {
      $('#firstNameError').text('First name can only contain letters');
      $('#firstName').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    }

    const lastName = $('#lastName').val().trim();
    if(!lastName) {
      $('#lastNameError').text('Last name is required');
      $('#lastName').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    } else if(lastName.length < 2) {
      $('#lastNameError').text('Last name must be at least 2 characters');
      $('#lastName').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    } else if(!/^[a-zA-Z\s'-]+$/.test(lastName)) {
      $('#lastNameError').text('Last name can only contain letters');
      $('#lastName').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    }

    const email = $('#email').val().trim();
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if(!email) {
      $('#emailError').text('Email is required');
      $('#email').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    } else if(!emailRegex.test(email)) {
      $('#emailError').text('Please enter a valid email address');
      $('#email').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    }

    const country = $('#country').val();
    if(!country) {
      $('#countryError').text('Please select a country');
      $('#country').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    }

    const phone = $('#phone').val().trim();
    const phoneRegex = /^[0-9]{7,15}$/;
    if(!phone) {
      $('#phoneError').text('Phone number is required');
      $('.phone-input-group').find('.form-input-wrapper').addClass('has-error');
      isValid = false;
    } else if(!phoneRegex.test(phone)) {
      $('#phoneError').text('Please enter a valid phone number (7-15 digits)');
      $('.phone-input-group').find('.form-input-wrapper').addClass('has-error');
      isValid = false;
    }

    const experience = $('#experience').val();
    if(!experience) {
      $('#experienceError').text('Please select your experience level');
      $('#experience').closest('.form-input-wrapper').addClass('has-error');
      isValid = false;
    }

    if(!$('#termsAccepted').is(':checked')) {
      $('#termsError').text('You must accept the Privacy Policy and Terms and Conditions');
      isValid = false;
    }

    if(!isValid) {
      $('html, body').animate({
        scrollTop: $('.has-error:first').offset().top - 100
      }, 500);
      return;
    }

    const formData = $(this).serialize();
    const formUrl = $(this).attr('action');

    $.ajax({
      type: 'POST',
      url: formUrl,
      data: formData,
      dataType: 'json',
      success: function(response) {
        if(response.success) {
          $('#submissionId').text(response.submission_id);
          $('#userName').text(response.user_name);

          showPopup()

          $('#subscriptionForm')[0].reset();
        }
      },
      error: function(xhr, status, error) {
        if (xhr.responseJSON && xhr.responseJSON.errors) {
          const errors = xhr.responseJSON.errors;
        
          if (errors.first_name) $('#firstNameError').text(errors.first_name);
          if (errors.last_name) $('#lastNameError').text(errors.last_name);
          if (errors.email) $('#emailError').text(errors.email);
          if (errors.phone) $('#phoneError').text(errors.phone);
          if (errors.country) $('#countryError').text(errors.country);
          if (errors.experience) $('#experienceError').text(errors.experience);
        
          return;
        }
      
        alert('Server error, please try again.');
        console.error('Form submission error:', error);
      }
    });
  });

  function showPopup() {
    document.getElementById("successPopup").style.display = "flex";
  }

  document.getElementById("closePopupBtn").addEventListener("click", () => {
    document.getElementById("successPopup").style.display = "none";
  });
});

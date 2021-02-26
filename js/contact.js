function submitToAPI(e) {
	e.preventDefault();
	var URL = "https://blymcp33bj.execute-api.eu-north-1.amazonaws.com/default";

	var name = document.getElementById("form_name").value;
	var email = document.getElementById("form_email").value;
	var message = document.getElementById("form_message").value;

	var nameRegularExpression = /[A-Za-z]{1}[A-Za-z]/;
	if (!nameRegularExpression.test(name)) {
		alert ("Name can not less than 2 char");
		return;
	}
	if ($("#form-email").val()=="") {
		alert ("Please enter your email id");
		return;
	}

	var emailRegularExpression = /^([\w-\.]+@([\w-]+\.)+[\w-]{2,6})?$/;
	if (!emailRegularExpression.test(email)) {
		alert ("Please enter valid email address");
		return;
	}

   var data =
   {
	  name : name,
	  email : email,
	  message : message
	};

	$.ajax(
	{
		type: "POST",
		url : "https://blymcp33bj.execute-api.eu-north-1.amazonaws.com/default/mail-forward-numerical-solution",
		dataType: "json",
		crossDomain: "false",
		contentType: "application/json; charset=utf-8",
		data: JSON.stringify(data),
		success: function ()
		{
			// clear form and show a success message
			alert("Message successfully sent.");
			document.getElementById("contact-form").reset();
			location.reload();
		},
		error: function ()
		{
			// show an error message
			alert("Message could not be sent due to an error.");
		}
	});
}

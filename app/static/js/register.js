// 模拟已存在的用户名和邮箱（用于本地演示）
const existingUsers = ["admin_123", "user123"];
const existingEmails = ["admin@example.com", "test@test.com"];

function validateForm() {
    // 重置所有错误信息
    resetErrorMessages();

    // 获取表单值
    var userid = document.forms["regForm"]["userid"].value.trim();
    var username = document.forms["regForm"]["username"].value.trim();
    var phone = document.forms["regForm"]["phone"].value.trim();
    var email = document.forms["regForm"]["email"].value.trim();
    var password = document.forms["regForm"]["password"].value;
    var confirmPassword = document.forms["regForm"]["confirmPassword"].value;

    var isValid = true;

    if(!/^\d+$/.test(userid)) {
    document.getElementById("userid-error").innerHTML = "Must number.";
    return false;
    }

    // 用户名验证（至少3个字符）
    if (username.length < 3) {
        showError("username-error", "The username needs to be at least 3 characters long");
        isValid = false;
    }

    // 检查用户名是否已存在（本地模拟）
    if (existingUsers.includes(username)) {
        showError("username-error", "The username has already been registered");
        isValid = false;
    }

    // 电话号码验证（简单的手机号格式验证）
    var phoneRegex = /^1[2-9]\d{9}$/;
    if (!phoneRegex.test(phone)) {
        showError("phone-error", "Please enter a valid mobile phone number");
        isValid = false;
    }

    // 邮箱格式验证
    var emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
        showError("email-error", "Please enter a valid email address");
        isValid = false;
    }

    // 检查邮箱是否已存在（本地模拟）
    if (existingEmails.includes(email)) {
        showError("email-error", "This email address has been registered");
        isValid = false;
    }

    // 密码强度验证（至少6个字符）
    if (password.length < 6) {
        showError("password-error", "The password needs to be at least 6 characters long");
        isValid = false;
    }

    // 确认密码验证
    if (password !== confirmPassword) {
        showError("confirmPassword-error", "The password entered twice is inconsistent");
        isValid = false;
    }

    // 如果验证通过
    if (isValid) {
        // 显示成功消息
        document.getElementById("success-message").style.display = "block";

        // 5秒后自动跳转到登录页面（用例要求）
        setTimeout(function () {
            window.location.href = "login.html";
        }, 5000);

        // 阻止表单提交（因为我们只是模拟）
        return false;
    }

    return false;
}

// 显示错误消息
function showError(elementId, message) {
    var errorElement = document.getElementById(elementId);
    errorElement.textContent = message;
}

// 重置所有错误消息
function resetErrorMessages() {
    var errorElements = document.querySelectorAll(".error-message");
    errorElements.forEach(function (element) {
        element.textContent = "";
    });
}

document.addEventListener('DOMContentLoaded', function () {

    const editInfoBtn = document.getElementById('edit-info-btn');
    const cancelEditBtn = document.getElementById('cancel-edit');
    const profileForm = document.getElementById('profile-form');
    const profileInfo = document.getElementById('profile-info');
    const successMessage = document.getElementById('success-message');
    const avatarUpload = document.getElementById('avatar-upload');
    const userAvatar = document.getElementById('user-avatar');

    const userData = {
        userid :'10001',
        username: 'user123',
        phone: '13800138000',
        email: 'user@example.com',
        age: '25',
        gender: '1',
        occupation: 'Designer'
    };


    initUserProfile();


    editInfoBtn.addEventListener('click', function () {
        profileInfo.style.display = 'none';
        profileForm.style.display = 'block';
        fillFormWithUserData();
    });


    cancelEditBtn.addEventListener('click', function () {
        profileForm.style.display = 'none';
        profileInfo.style.display = 'block';
    });


    profileForm.addEventListener('submit', function (e) {
        e.preventDefault();
        validateAndSaveForm();
    });

    avatarUpload.addEventListener('change', function (e) {
        const file = e.target.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function (event) {
                userAvatar.src = event.target.result;
                // Here you can add code to upload avatar to server
            };
            reader.readAsDataURL(file);
        }
    });

    // Initialize user profile display
    function initUserProfile() {
        document.getElementById('display-userid').textContent = userData.UserID;
        document.getElementById('username-display').textContent = userData.username;
        document.getElementById('user-email').textContent = userData.useremail;

        document.getElementById('display-username').textContent = userData.username;
        document.getElementById('display-phone').textContent = userData.phone;
        document.getElementById('display-email').textContent = userData.useremail;
        document.getElementById('display-age').textContent = userData.age;

        //  Set gender display
        if (userData.gender === '1') {
            document.getElementById('display-gender').textContent = 'Male';
        } else if (userData.gender === '2') {
            document.getElementById('display-gender').textContent = 'Female';
        } else {
            document.getElementById('display-gender').textContent = 'Other';
        }

        document.getElementById('display-occupation').textContent = userData.occupation;
    }

    // Fill form with user data
    function fillFormWithUserData() {
        document.getElementById('userid').value = userData.UserID;
        document.getElementById('username').value = userData.username;
        document.getElementById('phone').value = userData.phone;
        document.getElementById('email').value = userData.email;
        document.getElementById('age').value = userData.age;

        // Set gender radio buttons
        document.querySelector(`input[name="gender"][value="${userData.gender}"]`).checked = true;

        document.getElementById('occupation').value = userData.occupation;
    }

    // Validate and save form
    function validateAndSaveForm(e) {
    e.preventDefault();
    
    // 重置错误消息
    document.querySelectorAll('.error-message').forEach(el => el.textContent = '');
    
    // 获取表单数据
    const formData = {
        userid: document.getElementById('userid').value.trim(),
        username: document.getElementById('username').value.trim(),
        phone: document.getElementById('phone').value.trim(),
        useremail: document.getElementById('useremail').value.trim(),
        age: document.getElementById('age').value,
        gender: document.querySelector('input[name="gender"]:checked').value,
        occupation: document.getElementById('occupation').value.trim()
    };

    // 简单的客户端验证
    let isValid = true;
    if (formData.username.length < 3) {
        document.getElementById('username-error').textContent = 'Username must be at least 3 characters';
        isValid = false;
    }
    if (!isValid) return;

    // 提交数据
    fetch('/personal', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: new URLSearchParams(formData)
    })
    .then(response => {
        if (!response.ok) throw new Error(response.statusText);
        return response.text();
    })
    .then(message => {
        // 更新显示
        document.getElementById('display-username').textContent = formData.username;
        document.getElementById('display-phone').textContent = formData.phone;
        document.getElementById('display-email').textContent = formData.useremail;
        document.getElementById('display-age').textContent = formData.age;
        document.getElementById('display-occupation').textContent = formData.occupation;
        
        // 更新性别显示
        const genderDisplay = {
            '1': 'Male',
            '2': 'Female',
            '0': 'Other'
        };
        document.getElementById('display-gender').textContent = genderDisplay[formData.gender];
        
        // 显示成功消息
        successMessage.style.display = 'block';
        profileForm.style.display = 'none';
        profileInfo.style.display = 'block';
        
        setTimeout(() => {
            successMessage.style.display = 'none';
        }, 3000);
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Update failed: ' + error.message);
    });
}


    // Save data to server (example function)
    function saveUserDataToServer(data) {
        // This should be the AJAX request to the server
        console.log('Saving user data:', data);

    }
});
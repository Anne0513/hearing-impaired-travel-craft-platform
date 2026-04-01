document.addEventListener('DOMContentLoaded', function () {
    // 初始隐藏2FA区域
    const twoFactorAuth = document.getElementById('two-factor-auth');
    twoFactorAuth.style.display = 'none';

    // 2FA显示控制（根据用户名动态显示/隐藏）
    document.getElementById('username').addEventListener('input', function () {
        const username = this.value.trim(); // 获取用户名并去除首尾空格
        console.log('Username input:', username); // 调试信息，检查用户名是否正确获取

        // 检查用户名是否以 'admin_' 开头
        if (username.startsWith('admin_')) {
            console.log('Admin user detected, showing 2FA'); // 调试信息
            twoFactorAuth.style.display = 'block'; // 显示2FA区域
        } else {
            console.log('Non-admin user detected, hiding 2FA'); // 调试信息
            twoFactorAuth.style.display = 'none'; // 隐藏2FA区域
            document.getElementById('verification-code').value = ''; // 清空验证码输入
        }
    });

    // 登录表单提交逻辑
    document.getElementById('loginForm').addEventListener('submit', function (event) {
        event.preventDefault();

        // 重置消息
        document.getElementById('error-message').style.display = 'none';
        document.getElementById('success-message').style.display = 'none';
        document.getElementById('code-error').textContent = '';

        const username = document.getElementById('username').value.trim();
        const userpassword = document.getElementById('userpassword').value;
        const isAdmin = username.startsWith('admin_');
        const verificationCode = document.getElementById('verification-code').value;

        // 前端验证
        if (!username || !userpassword) {
            showError('error-message', 'Username and password are required');
            return;
        }

        if (isAdmin && !verificationCode) {
            showError('code-error', 'Verification code is required for admin');
            return;
        }

        // 改为传统表单提交方式，而不是fetch
        // 这样可以让浏览器自动处理重定向
        document.getElementById('loginForm').submit();
    })
});
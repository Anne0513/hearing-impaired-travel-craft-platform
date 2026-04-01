document.addEventListener('DOMContentLoaded', function () {
    // 1. 模态框控制 - 统一使用 editModal
    const editModal = document.getElementById('editModal');
    const deleteModal = document.getElementById('deleteModal');

    // 打开编辑模态框
    document.querySelectorAll('.edit-btn').forEach(btn => {
        btn.addEventListener('click', function () {
            document.getElementById('editUserId').value = this.dataset.id;
            document.getElementById('displayId').textContent = this.dataset.id;
            document.getElementById('editUsername').value = this.dataset.username;
            document.getElementById('editEmail').value = this.dataset.email;
            document.getElementById('editPhone').value = this.dataset.phone;
            editModal.style.display = 'block';
        });
    });

    // 打开删除确认框
    document.querySelectorAll('.delete-btn').forEach(btn => {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            document.getElementById('deleteUserId').value = this.closest('tr').cells[0].textContent;
            deleteModal.style.display = 'block';
        });
    });

    // 关闭模态框 - 统一使用 editModal
    document.querySelectorAll('.close, #cancelEdit, .cancel-btn').forEach(btn => {
        btn.addEventListener('click', function () {
            editModal.style.display = 'none';
            deleteModal.style.display = 'none';
        });
    });

    // 点击外部关闭 - 统一使用 editModal
    window.addEventListener('click', function (e) {
        if (e.target === editModal) editModal.style.display = 'none';
        if (e.target === deleteModal) deleteModal.style.display = 'none';
    });

    // 表单提交处理 - 通过模态框ID获取表单
    // 修改编辑表单的提交处理
    document.querySelector('#editUserForm').addEventListener('submit', function (e) {
        e.preventDefault();

        if (!confirm('Confirm changes to this user?')) {
            return;
        }

        const formData = new FormData(this);

        fetch(this.action, {
            method: 'POST',
            body: formData,
            headers: {
                'Accept': 'application/json'
            }
        })
            .then(response => {
                if (!response.ok) {
                    return response.text().then(text => { throw new Error(text) });
                }
                return response.json();
            })
            .then(data => {
                if (data.error) {
                    alert('Error: ' + data.error);
                } else {
                    alert(data.message);
                    window.location.reload();
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Error: ' + error.message);
            });
    });


// 修改删除表单的提交处理
document.querySelector('#deleteModal form').addEventListener('submit', function (e) {
    e.preventDefault();

    if (!confirm('Are you sure you want to delete this user?')) {
        return;
    }

    const formData = new FormData(this);

    fetch(this.action, {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert('Error: ' + data.error);
            } else {
                alert(data.message);
                window.location.reload(); // 刷新页面更新列表
            }
        })
        .catch(error => {
            alert('Error: ' + error);
        });
});

// 搜索功能实现
const userSearch = document.getElementById('userSearch');
const clearSearch = document.getElementById('clearSearch');

function filterUsers() {
    const searchTerm = userSearch.value.trim().toLowerCase();
    const rows = document.querySelectorAll('.user-table tbody tr');

    rows.forEach(row => {
        const cells = row.querySelectorAll('td');
        const shouldShow = Array.from(cells)
            .slice(0, 4) // 搜索前4列
            .some(cell => cell.textContent.toLowerCase().includes(searchTerm));

        row.style.display = shouldShow ? '' : 'none';
    });
}

// 搜索事件监听
userSearch.addEventListener('input', filterUsers);

clearSearch.addEventListener('click', function (e) {
    e.preventDefault();
    userSearch.value = '';
    filterUsers();
});

// 初始化显示所有用户
filterUsers();

})

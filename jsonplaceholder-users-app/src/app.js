const fetchUsers = async () => {
    try {
        const response = await fetch('https://jsonplaceholder.typicode.com/users');
        const users = await response.json();
        populateTable(users);
    } catch (error) {
        console.error('Error fetching user data:', error);
    }
};

const populateTable = (users) => {
    const tableBody = document.getElementById('user-table-body');
    users.forEach((user, index) => {
        const row = document.createElement('tr');
        row.className = index % 2 === 0 ? 'even-row' : 'odd-row';

        row.innerHTML = `
            <td>${user.id}</td>
            <td>${user.name}</td>
            <td>${user.username}</td>
            <td>${user.email}</td>
            <td>${user.address.city}</td>
        `;
        tableBody.appendChild(row);
    });
};

document.addEventListener('DOMContentLoaded', fetchUsers);
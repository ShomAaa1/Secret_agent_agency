const themeToggle = document.getElementById('theme-toggle');

// при загрузке страницы проверяем сохранённую тему
if (localStorage.getItem('theme') === 'dark') {
    document.body.classList.add('dark_theme');
    themeToggle.textContent = 'Светлая тема';
}

themeToggle.addEventListener('click', () => {
    document.body.classList.toggle('dark_theme');

    if (document.body.classList.contains('dark_theme')) {
        themeToggle.textContent = 'Светлая тема';
        localStorage.setItem('theme', 'dark'); // сохраняем выбор
    } else {
        themeToggle.textContent = 'Тёмная тема';
        localStorage.setItem('theme', 'light');
    }
});

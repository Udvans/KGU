document.querySelectorAll('.spoiler-header').forEach(header => {
    header.addEventListener('click', function() {
        const spoiler = this.parentElement;
        const content = this.nextElementSibling;
        
        // Переключаем класс
        spoiler.classList.toggle('active');
        
        // Плавное открытие/закрытие через max-height
        if (spoiler.classList.contains('active')) {
            content.style.maxHeight = content.scrollHeight + "px";
        } else {
            content.style.maxHeight = null;
        }
    });
});
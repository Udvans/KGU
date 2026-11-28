// Правильные ответы
const correctAnswers = {
q1: 'b',
q2: 'a',
q3: 'b',
q4: 'c',
q5: 'b'
};

// Функция проверки ответов
function checkAnswers() {
let correctCount = 0;
let totalQuestions = Object.keys(correctAnswers).length;
const form = document.getElementById('testForm');
const formData = new FormData(form);

// Проверяем каждый вопрос
for (let question in correctAnswers) {
    const userAnswer = formData.get(question);
    const questionElement = document.querySelector(`input[name="${question}"]`).closest('.question');
    
    // Убираем предыдущие стили
    questionElement.style.background = '#f9f9f9';
    
    if (userAnswer === correctAnswers[question]) {
        correctCount++;
        questionElement.style.background = '#4ea150';
    } else if (userAnswer) {
        questionElement.style.background = '#a0a0a0';
    }
}

// Выводим результат
const resultElement = document.getElementById('result');
resultElement.textContent = `${correctCount} из ${totalQuestions} правильных ответов. `;

if (correctCount === totalQuestions) {
    resultElement.className = 'correct';
    resultElement.textContent += 'Все правильно!';
} else if (correctCount >= totalQuestions / 2) {
    resultElement.className = 'correct';
    resultElement.textContent += 'Приемлемо';
} else {
    resultElement.className = 'incorrect';
    resultElement.textContent += 'Плохо';
}
}

// Функция сброса формы
function resetForm() {
const form = document.getElementById('testForm');
form.reset();

// Сбрасываем стили вопросов
const questions = document.querySelectorAll('.question');
questions.forEach(question => {
    question.style.background = '#f9f9f9';
    question.style.borderLeftColor = '#4CAF50';
});

// Сбрасываем результат
const resultElement = document.getElementById('result');
resultElement.textContent = '-';
resultElement.className = '';
}
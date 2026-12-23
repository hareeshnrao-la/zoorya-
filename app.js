import {
    customFetch,
    checkSilentLogin,
    executeLogout
} from './auth-core.js';

let currentMood = 'Descriptive';
let currentUser = '';

function switchTab(name, btn) {
    document.querySelectorAll('.tab-link').forEach(b => {
        b.classList.remove('active');
    });

    document.querySelectorAll('.content-section').forEach(s => {
        s.classList.remove('active');
    });

    if (btn) {
        btn.classList.add('active');
    }

    const target = document.getElementById(`tab-${name}`);

    if (target) {
        target.classList.add('active');
    }
}

async function logout() {
    await executeLogout();
}

window.switchTab = switchTab;
window.logout = logout;



    currentUser = localStorage.getItem('zr_user') || '';

    const badge = document.getElementById('userBadge');

    if (badge) {
        badge.textContent = currentUser || 'Scholar';
    }

    const moodButtons = document.querySelectorAll('.mode-opt');

    moodButtons.forEach(button => {

        button.addEventListener('click', async () => {

            moodButtons.forEach(b => {
                b.classList.remove('active');
            });

            button.classList.add('active');

            currentMood = button.textContent.trim();

            try {
                await customFetch('/select_mood/', {
                    method: 'POST',
                    body: new URLSearchParams({
                        mood: currentMood
                    })
                });
            } catch (error) {
                console.error('Mood error:', error);
            }
        });

    });

    const generateBtn = document.getElementById('generateBtn');

    if (generateBtn) {

        generateBtn.addEventListener('click', async () => {

            const textElement = document.getElementById('moodText');
            const responseBox = document.getElementById('responseBox');

            const text = textElement?.value.trim();

            if (!text) {
                alert('Please enter something to learn.');
                return;
            }

            responseBox.style.display = 'block';
            responseBox.textContent = 'Zoorya is thinking...';

            try {

                const response = await customFetch('/generate/', {
                    method: 'POST',
                    body: new URLSearchParams({
                        question: text,
                        mood: currentMood,
                        student_name: currentUser
                    })
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.detail || data.error || 'AI request failed.');
                }

                responseBox.innerHTML =
                    `<strong>Zoorya (${currentMood})</strong><br><br>` +
                    (data.answer || 'No answer returned.')
                        .replace(/\n/g, '<br>');

            } catch (error) {

                console.error('Generate error:', error);

                responseBox.textContent =
                    error.message || 'Could not connect to Zoorya.';
            }

        });

    }

    const submitRegBtn = document.getElementById('submitRegBtn');

    if (submitRegBtn) {

        submitRegBtn.addEventListener('click', async () => {

            const name =
                document.getElementById('reg_name')?.value.trim();

            const email =
                document.getElementById('reg_email')?.value.trim();

            const className =
                document.getElementById('reg_class')?.value.trim();

            const section =
                document.getElementById('reg_section')?.value.trim();

            const topic =
                document.getElementById('reg_topic')?.value.trim();

            const style =
                document.getElementById('reg_style')?.value;

            const status =
                document.getElementById('regStatus');

            if (
                !name ||
                !email ||
                !className ||
                !section ||
                !topic ||
                !style
            ) {
                if (status) {
                    status.textContent = 'Please fill in all fields.';
                }

                return;
            }

            submitRegBtn.disabled = true;

            if (status) {
                status.textContent = 'Saving your details...';
            }

            try {

                const response = await customFetch(
                    '/save_student_form/',
                    {
                        method: 'POST',
                        body: new URLSearchParams({
                            name: name,
                            email: email,
                            class_name: className,
                            section: section,
                            interested_topic: topic,
                            communication_style: style
                        })
                    }
                );

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not save student details.'
                    );
                }

                if (status) {
                    status.textContent =
                        data.message || 'Details saved successfully!';
                }

            } catch (error) {

                console.error('Registration error:', error);

                if (status) {
                    status.textContent =
                        error.message ||
                        'Could not connect to backend.';
                }

            } finally {

                submitRegBtn.disabled = false;

            }

        });

    }

    const submitLessonBtn =
        document.getElementById('submitLessonBtn');

    if (submitLessonBtn) {

        submitLessonBtn.addEventListener('click', async () => {

            const subject =
                document.getElementById('lesson_subject')?.value.trim();

            const topic =
                document.getElementById('lesson_topic')?.value.trim();

            const explanation =
                document.getElementById('lesson_explanation')?.value.trim();

            const status =
                document.getElementById('lessonStatus');

            if (!subject || !topic || !explanation) {
                if (status) {
                    status.textContent = 'Please fill in all fields.';
                }
                return;
            }

            try {

                const response = await customFetch(
                    '/submit_lesson/',
                    {
                        method: 'POST',
                        body: new URLSearchParams({
                            subject,
                            topic,
                            explanation
                        })
                    }
                );

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not submit lesson.'
                    );
                }

                if (status) {
                    status.textContent =
                        data.message || 'Lesson submitted!';
                }

            } catch (error) {

                console.error('Lesson error:', error);

                if (status) {
                    status.textContent = error.message;
                }

            }

        });

    }

    const loadLessonsBtn =
        document.getElementById('loadLessonsBtn');

    if (loadLessonsBtn) {

        loadLessonsBtn.addEventListener('click', async () => {

            try {

                const response =
                    await customFetch('/get_lessons/');

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not load lessons.'
                    );
                }

                const list =
                    document.getElementById('lessonsList');

                if (!data.lessons || data.lessons.length === 0) {
                    list.innerHTML = '<p>No lessons yet.</p>';
                    return;
                }

                list.innerHTML = data.lessons.map(lesson => `
                    <div class="card">
                        <strong>
                            ${lesson.subject} — ${lesson.topic}
                        </strong>
                        <p>
                            ${lesson.explanation}
                        </p>
                    </div>
                `).join('');

            } catch (error) {

                console.error('Lessons error:', error);

                alert(error.message);

            }

        });

    }

    const submitDoubtBtn =
        document.getElementById('submitDoubtBtn');

    if (submitDoubtBtn) {

        submitDoubtBtn.addEventListener('click', async () => {

            const studentName =
                document.getElementById('doubt_name')?.value.trim();

            const topic =
                document.getElementById('doubt_topic')?.value.trim();

            const doubt =
                document.getElementById('doubt_text')?.value.trim();

            const status =
                document.getElementById('doubtStatus');

            if (!studentName || !topic || !doubt) {

                if (status) {
                    status.textContent = 'Please fill in all fields.';
                }

                return;
            }

            try {

                const response =
                    await customFetch('/add_doubt/', {
                        method: 'POST',
                        body: new URLSearchParams({
                            student_name: studentName,
                            topic,
                            doubt
                        })
                    });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not submit doubt.'
                    );
                }

                if (status) {
                    status.textContent =
                        data.message || 'Doubt submitted!';
                }

            } catch (error) {

                console.error('Doubt error:', error);

                if (status) {
                    status.textContent = error.message;
                }

            }

        });

    }

    const loadDoubtsBtn =
        document.getElementById('loadDoubtsBtn');

    if (loadDoubtsBtn) {

        loadDoubtsBtn.addEventListener('click', async () => {

            try {

                const response =
                    await customFetch('/get_doubts/');

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not load doubts.'
                    );
                }

                const list =
                    document.getElementById('doubtsList');

                if (!data.doubts || data.doubts.length === 0) {
                    list.innerHTML = '<p>No doubts yet.</p>';
                    return;
                }

                list.innerHTML = data.doubts.map(doubt => `
                    <div class="card">
                        <strong>${doubt.student_name}</strong>
                        —
                        <em>${doubt.topic}</em>

                        <p>
                            ${doubt.doubt}
                        </p>
                    </div>
                `).join('');

            } catch (error) {

                console.error('Doubts error:', error);

                alert(error.message);

            }

        });

    }

    const assignHwBtn =
        document.getElementById('assignHwBtn');

    if (assignHwBtn) {

        assignHwBtn.addEventListener('click', async () => {

            const studentName =
                document.getElementById('hw_name')?.value.trim();

            const subject =
                document.getElementById('hw_subject')?.value.trim();

            const topic =
                document.getElementById('hw_topic')?.value.trim();

            const task =
                document.getElementById('hw_task')?.value.trim();

            const dueDate =
                document.getElementById('hw_due')?.value;

            const status =
                document.getElementById('hwStatus');

            if (
                !studentName ||
                !subject ||
                !topic ||
                !task ||
                !dueDate
            ) {

                if (status) {
                    status.textContent =
                        'Please fill in all fields.';
                }

                return;
            }

            try {

                const response =
                    await customFetch('/assign_homework/', {
                        method: 'POST',
                        body: new URLSearchParams({
                            student_name: studentName,
                            subject,
                            topic,
                            homework_task: task,
                            due_date: dueDate
                        })
                    });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not assign homework.'
                    );
                }

                if (status) {
                    status.textContent =
                        data.message || 'Homework assigned!';
                }

            } catch (error) {

                console.error('Homework error:', error);

                if (status) {
                    status.textContent = error.message;
                }

            }

        });

    }

    const loadHwBtn =
        document.getElementById('loadHwBtn');

    if (loadHwBtn) {

        loadHwBtn.addEventListener('click', async () => {

            const name =
                document.getElementById('hw_search')?.value.trim();

            if (!name) {
                alert('Enter a student name.');
                return;
            }

            try {

                const response =
                    await customFetch(
                        `/get_homework/${encodeURIComponent(name)}`
                    );

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.detail ||
                        data.error ||
                        'Could not load homework.'
                    );
                }

                const list =
                    document.getElementById('hwList');

                if (
                    !data.homework_list ||
                    data.homework_list.length === 0
                ) {

                    list.innerHTML =
                        `<p>${data.message || 'No homework found.'}</p>`;

                    return;
                }

                list.innerHTML =
                    data.homework_list.map(homework => `
                        <div class="card">

                            <strong>
                                ${homework.subject}
                                —
                                ${homework.topic}
                            </strong>

                            <p>
                                ${homework.homework_task}
                            </p>

                            <small>
                                Due: ${homework.due_date}
                            </small>

                        </div>
                    `).join('');

            } catch (error) {

                console.error('Homework loading error:', error);

                alert(error.message);

            }

        });

    }

;
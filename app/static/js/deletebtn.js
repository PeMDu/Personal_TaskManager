const addTaskForm = document.getElementById('add-task-form');

document.querySelectorAll('.delete-btn').forEach(btn => {
  btn.addEventListener('click', async (e) => {
    e.preventDefault();
    const form = btn.closest('form');
    const taskDiv = btn.closest('.task');

    const response = await fetch(form.action, {
      method: 'POST',
    });

    if (response.ok) {
      if (form.action.includes('delete_task')) {
        const memoryBin = document.getElementById('memory-tasks');
        const taskTitle = taskDiv.querySelector('span').textContent;
        const status = taskDiv.closest('.task-section').querySelector('h3').textContent;

        taskDiv.querySelector('span').textContent = `${taskTitle} (${status})`;

        const newForm = taskDiv.querySelector('form');
        newForm.action = `/delete_forever/${taskDiv.dataset.id}`;
        newForm.querySelector('button').textContent = '🗑️ Delete Forever';

        memoryBin.appendChild(taskDiv);
      } else {
        taskDiv.remove();
      }
    }
  });
});

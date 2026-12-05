const form = document.querySelector('#filters');
const query = document.querySelector('#query');
const stage = document.querySelector('#stage');
const task = document.querySelector('#task');
const count = document.querySelector('#count');
const records = Array.from(document.querySelectorAll('.record'));
const searchable = records.map(record => record.textContent.toLowerCase());
function filter() {
  const term = query.value.trim().toLowerCase();
  let visible = 0;
  records.forEach((record, index) => {
    const match = searchable[index].includes(term) && (!stage.value || record.dataset.stage === stage.value) && (!task.value || record.dataset.task === task.value);
    record.hidden = !match;
    if (match) visible++;
  });
  count.textContent = visible ? visible + (visible === 1 ? ' study' : ' studies') : 'No matching studies. Try a different search or reset the filters.';
}
function openLinkedStudy() {
  const record = document.getElementById(location.hash.slice(1));
  if (record && record.classList.contains('record')) {
    if (record.hidden) form.reset();
    record.open = true;
    record.scrollIntoView();
  }
}
form.hidden = false;
form.addEventListener('input', filter);
form.addEventListener('submit', event => event.preventDefault());
form.addEventListener('reset', () => requestAnimationFrame(filter));
window.addEventListener('hashchange', openLinkedStudy);
openLinkedStudy();

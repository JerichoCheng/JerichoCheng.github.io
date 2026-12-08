const { copy, copied, failed } = document.currentScript.dataset;
if (navigator.clipboard) {
  document.querySelectorAll('.post-content pre > code').forEach(code => {
    const container = code.closest('.highlight') || code.parentElement;
    container.classList.add('has-code-copy');
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-code';
    button.textContent = copy;
    let reset;
    button.addEventListener('click', async () => {
      clearTimeout(reset);
      try {
        await navigator.clipboard.writeText(code.textContent);
        button.textContent = copied;
      } catch {
        button.textContent = failed;
      }
      reset = setTimeout(() => { button.textContent = copy; }, 2200);
    });
    container.append(button);
  });
}

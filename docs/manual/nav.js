const manualNav = document.querySelector('.mast nav');
const currentPage = manualNav.querySelector('[aria-current="page"]');

function revealCurrentPage() {
  const endPadding = parseFloat(getComputedStyle(manualNav).paddingInlineEnd);
  const currentEnd = currentPage.offsetLeft + currentPage.offsetWidth;
  const visibleEnd = manualNav.clientWidth - endPadding;
  if (currentEnd > visibleEnd) {
    manualNav.scrollLeft = currentEnd - visibleEnd;
  }
}

revealCurrentPage();

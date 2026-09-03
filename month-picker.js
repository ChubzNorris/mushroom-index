/* ---- Month picker UI for seasonal filtering ---- */
function initMonthPicker() {
  const monthBtns = document.querySelectorAll('.month-btn');
  if (!monthBtns.length) return;
  
  // Highlight current month
  const now = new Date();
  const currentMonth = now.getMonth();
  monthBtns.forEach(btn => {
    const month = parseInt(btn.dataset.month);
    const season = btn.dataset.season;
    
    // Highlight current month
    if (month === currentMonth) {
      btn.classList.add('current-month');
    }
    
    // Add seasonal color coding
    btn.classList.add(season);
    
    // Click handler
    btn.addEventListener('click', () => {
      // Clear other selections
      monthBtns.forEach(b => b.classList.remove('selected'));
      // Select this month
      btn.classList.add('selected');
      
      // Set season filter
      state.filters.season = season;
      if (state.lastFacets) {
        renderFilters(state.lastFacets);
      }
      refresh();
      
      // Update the "This season" label
      const seasonLabel = el('qf-season-label');
      if (seasonLabel) {
        seasonLabel.textContent = season.charAt(0).toUpperCase() + season.slice(1);
      }
    });
  });
}

const avatarDropDown = document.querySelector('.dropdown-button')
const dropdownMenu = document.querySelector('.dropdown-menu')


avatarDropDown?.addEventListener('click', (e) => {
        // Prevents this click from immediately triggering the document listener
        e.stopPropagation(); 
        dropdownMenu.classList.toggle('show')
    }
);

// Remove '.show' when clicking anywhere outside
document.addEventListener('click', (e) => {
  const clickedInsideTrigger =  avatarDropDown?.contains(e.target)
  const clickedInsideMenu = dropdownMenu?.contains(e.target)
  
  if (!clickedInsideTrigger && !clickedInsideMenu)
    dropdownMenu?.classList.remove('show')
})

// Select ALL close icons across all cards
const closeButtons = document.querySelectorAll(".card__content .icon.close")

// loop through each close icon & attach a click listener
closeButtons?.forEach( (btn) =>
    btn.addEventListener('click', (e)=>{

        // Find the closest parent '.card__content' of the clicked icon and remove it
        const parentCard = e.currentTarget.closest('.card__content')
        parentCard.remove();
    })
)

const cards = document.querySelectorAll(".card__content")

cards?.forEach((card)=>{
    card.addEventListener('mouseover', (e)=>{
        e.currentTarget.classList.add('recolor')
    })

    card.addEventListener('mouseout', (e)=>{
        e.currentTarget.classList.remove('recolor')
    })
})


/**  ======  Image Upload ======  */
const photoInput = document.querySelector("#avatar")
const photoPreview = document.querySelector("#avatar-preview")

photoInput?.addEventListener('change', (e) => {

    // same as `const file = e.currentTarget.files[0];`
    const [file] = e.currentTarget.files;
    if(!file || !photoPreview) return;

    // release preview object from memory if one already exist
    if(photoPreview.src.startsWith('blob:'))
        URL.revokeObjectURL(photoPreview.src)

    // create preview Image to upload
    photoPreview.src = URL.createObjectURL(file)
})



/** ====== Sticky Header ====== */
// const header = document.querySelector('.header')

// window.addEventListener('scroll', ()=>{
//     if(window.scrollY > 80 ) header.classList.add('scrolled')
//     else header.classList.remove('scrolled')
// })
const header = document.querySelector('.header');

window.addEventListener('scroll', () => {
  if (window.scrollY > 50) {
    if (!header.classList.contains('scrolled')) {
      // Reserve the header's exact height in the layout before fixing it
      document.body.style.paddingTop = `${header.offsetHeight}px`;
      header.classList.add('scrolled');
    }
  } else {
    if (header.classList.contains('scrolled')) {
      // Remove the extra padding once the header returns to normal flow
      document.body.style.paddingTop = '0px';
      header.classList.remove('scrolled');
    }
  }
});


/** ======= Topic and Activities ======= */
const topicsBtn = document.querySelector('#topics-btn') 
const activitiesBtn = document.querySelector('#activities-btn') 

const topics = document.querySelector('.topics')
const activities = document.querySelector('.activities')

topicsBtn?.addEventListener('click', (e)=>{
    activities.classList.remove('activities--show')
    topics.classList.toggle('topics--show')
})

activitiesBtn?.addEventListener('click', (e)=>{
    topics.classList.remove('topics--show')
    activities.classList.toggle('activities--show')
})

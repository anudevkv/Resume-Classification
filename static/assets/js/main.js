/**
* Template Name: eNno
* Template URL: https://bootstrapmade.com/enno-free-simple-bootstrap-template/
* Updated: Aug 07 2024 with Bootstrap v5.3.3
* Author: BootstrapMade.com
* License: https://bootstrapmade.com/license/
*/

(function() {
  "use strict";

  /**
   * Apply .scrolled class to the body as the page is scrolled down
   */
  function toggleScrolled() {
    const selectBody = document.querySelector('body');
    const selectHeader = document.querySelector('#header');
    if (!selectHeader.classList.contains('scroll-up-sticky') && !selectHeader.classList.contains('sticky-top') && !selectHeader.classList.contains('fixed-top')) return;
    window.scrollY > 100 ? selectBody.classList.add('scrolled') : selectBody.classList.remove('scrolled');
  }

  document.addEventListener('scroll', toggleScrolled);
  window.addEventListener('load', toggleScrolled);

  /**
   * Mobile nav toggle
   */
  const mobileNavToggleBtn = document.querySelector('.mobile-nav-toggle');

  function mobileNavToogle() {
    document.querySelector('body').classList.toggle('mobile-nav-active');
    mobileNavToggleBtn.classList.toggle('bi-list');
    mobileNavToggleBtn.classList.toggle('bi-x');
  }
  mobileNavToggleBtn.addEventListener('click', mobileNavToogle);

  /**
   * Keep mobile nav visible when clicking options - all options remain visible
   * Menu stays open when clicking navigation links so all options remain visible
   * Removed the auto-close functionality that was hiding the menu on click
   */
  // Navigation links no longer auto-close the mobile menu
  // All options remain visible when clicking any option
  // User can manually close menu using the toggle button if needed

  /**
   * Toggle mobile nav dropdowns
   */
  document.querySelectorAll('.navmenu .toggle-dropdown').forEach(navmenu => {
    navmenu.addEventListener('click', function(e) {
      e.preventDefault();
      this.parentNode.classList.toggle('active');
      this.parentNode.nextElementSibling.classList.toggle('dropdown-active');
      e.stopImmediatePropagation();
    });
  });

  /**
   * Preloader
   */
  const preloader = document.querySelector('#preloader');
  if (preloader) {
    window.addEventListener('load', () => {
      preloader.remove();
    });
  }

  /**
   * Scroll top button
   */
  let scrollTop = document.querySelector('.scroll-top');

  function toggleScrollTop() {
    if (scrollTop) {
      window.scrollY > 100 ? scrollTop.classList.add('active') : scrollTop.classList.remove('active');
    }
  }
  scrollTop.addEventListener('click', (e) => {
    e.preventDefault();
    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  });

  window.addEventListener('load', toggleScrollTop);
  document.addEventListener('scroll', toggleScrollTop);

  /**
   * Animation on scroll function and init
   */
  function aosInit() {
    AOS.init({
      duration: 600,
      easing: 'ease-in-out',
      once: true,
      mirror: false
    });
  }
  window.addEventListener('load', aosInit);

  /**
   * Initiate glightbox
   */
  const glightbox = GLightbox({
    selector: '.glightbox'
  });

  /**
   * Initiate Pure Counter
   */
  new PureCounter();

  /**
   * Init isotope layout and filters
   */
  document.querySelectorAll('.isotope-layout').forEach(function(isotopeItem) {
    let layout = isotopeItem.getAttribute('data-layout') ?? 'masonry';
    let filter = isotopeItem.getAttribute('data-default-filter') ?? '*';
    let sort = isotopeItem.getAttribute('data-sort') ?? 'original-order';

    let initIsotope;
    imagesLoaded(isotopeItem.querySelector('.isotope-container'), function() {
      initIsotope = new Isotope(isotopeItem.querySelector('.isotope-container'), {
        itemSelector: '.isotope-item',
        layoutMode: layout,
        filter: filter,
        sortBy: sort
      });
    });

    isotopeItem.querySelectorAll('.isotope-filters li').forEach(function(filters) {
      filters.addEventListener('click', function() {
        isotopeItem.querySelector('.isotope-filters .filter-active').classList.remove('filter-active');
        this.classList.add('filter-active');
        initIsotope.arrange({
          filter: this.getAttribute('data-filter')
        });
        if (typeof aosInit === 'function') {
          aosInit();
        }
      }, false);
    });

  });

  /**
   * Init swiper sliders
   */
  function initSwiper() {
    document.querySelectorAll(".init-swiper").forEach(function(swiperElement) {
      let config = JSON.parse(
        swiperElement.querySelector(".swiper-config").innerHTML.trim()
      );

      if (swiperElement.classList.contains("swiper-tab")) {
        initSwiperWithCustomPagination(swiperElement, config);
      } else {
        new Swiper(swiperElement, config);
      }
    });
  }

  window.addEventListener("load", initSwiper);

  /**
   * Correct scrolling position upon page load for URLs containing hash links.
   */
  window.addEventListener('load', function(e) {
    if (window.location.hash) {
      if (document.querySelector(window.location.hash)) {
        setTimeout(() => {
          let section = document.querySelector(window.location.hash);
          let scrollMarginTop = getComputedStyle(section).scrollMarginTop;
          window.scrollTo({
            top: section.offsetTop - parseInt(scrollMarginTop),
            behavior: 'smooth'
          });
        }, 100);
      }
    }
  });


// image drag and drop

    document.addEventListener("DOMContentLoaded", function() {
      const fileUploadElement = document.getElementById('fileUpload');
      const chosenFileElement = document.getElementById('chosen-file');
      const fileDropArea = document.getElementById('fileDropArea');
      const dragImage = document.getElementById('dragimage');
      const dragHeader = document.getElementById('dragheader');
      const uploadBtn = document.getElementById('uploadBtn');

      dragImage.style.display = 'none';
      document.getElementById('resultSection').style.display = 'none';

      const showFileName = (files) => {
        if (files.length > 0) {
          chosenFileElement.textContent = files[0].name;
          dragImage.style.display = 'block';
          dragHeader.style.display = 'none';
          dragImage.src = "https://cdn-icons-png.flaticon.com/512/337/337946.png"; 
          fileUploadElement.files = files;
        } else {
          chosenFileElement.textContent = 'No file chosen';
        }
      };

      fileDropArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileDropArea.classList.add('dragover');
      });

      fileDropArea.addEventListener('dragleave', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileDropArea.classList.remove('dragover');
      });

      fileDropArea.addEventListener('drop', (e) => {
        e.preventDefault();
        e.stopPropagation();
        fileDropArea.classList.remove('dragover');
        const files = e.dataTransfer.files;
        showFileName(files);
      });

      fileUploadElement.addEventListener('change', function() {
        showFileName(this.files);
      });

      // Upload and analyze
      uploadBtn.addEventListener('click', async function() {
        const file = fileUploadElement.files[0];
        if (!file) {
          alert("Please choose a file first!");
          return;
        }

        const formData = new FormData();
        formData.append('file', file);

        // Send to Flask /upload
        const response = await fetch('/upload', {
          method: 'POST',
          body: formData
        });

        const data = await response.json();

        if (data.success) {
          document.getElementById('resultSection').style.display = 'block';
          document.getElementById('category').textContent = data.category;
          document.getElementById('resume_text').textContent = data.text.slice(0, 1500); 
          document.getElementById('atsScore').textContent = data.ats_score+'%'; 
          document.getElementById('atsMatched').textContent = data.matched_skills; 
          document.getElementById('atsUnmatched').textContent = data.missing_skills; 

          var skills_have = document.getElementById('parent_skill');
          for(const i of data.skills){
            let child = document.createElement("li");
            child.textContent = i.toUpperCase();
            skills_have.appendChild(child);
          }
        } else {
          alert('Upload failed: ' + data.error);
        }
      });
    });


  /**
   * Navmenu Scrollspy
   */
  let navmenulinks = document.querySelectorAll('.navmenu a');

  function navmenuScrollspy() {
    navmenulinks.forEach(navmenulink => {
      if (!navmenulink.hash) return;
      let section = document.querySelector(navmenulink.hash);
      if (!section) return;
      let position = window.scrollY + 200;
      if (position >= section.offsetTop && position <= (section.offsetTop + section.offsetHeight)) {
        document.querySelectorAll('.navmenu a.active').forEach(link => link.classList.remove('active'));
        navmenulink.classList.add('active');
      } else {
        navmenulink.classList.remove('active');
      }
    })
  }
  window.addEventListener('load', navmenuScrollspy);
  document.addEventListener('scroll', navmenuScrollspy);

})();
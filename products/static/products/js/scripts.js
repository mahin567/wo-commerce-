// Simple thumbnail switcher
document.querySelectorAll('.thumbnails img').forEach(thumb => {
    thumb.addEventListener('click', function() {
        const mainImg = document.querySelector('.main-image');
        mainImg.src = this.src;
    });
});

// Add to cart alert (demo)
document.querySelectorAll('.add-to-cart, .add-to-cart-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        alert('Added to cart!');
    });
});
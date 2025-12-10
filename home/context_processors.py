def cart_item_count(request):
    """Return cart item count from session for templates."""
    cart = request.session.get('cart', {})
    try:
        count = sum(int(q) for q in cart.values())
    except Exception:
        count = 0
    return {'cart_count': count}

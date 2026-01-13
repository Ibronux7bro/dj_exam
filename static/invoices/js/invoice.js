function calculateRowTotal(quantityInput, priceInput, totalField) {
  const qty = parseFloat(quantityInput.value) || 0;
  const price = parseFloat(priceInput.value) || 0;
  totalField.value = qty * price;
  calculateInvoiceTotal();
}

function calculateInvoiceTotal() {
  let total = 0;
  document.querySelectorAll('.row-total').forEach(field => {
    total += parseFloat(field.value) || 0;
  });
  document.getElementById('invoice-total').innerText = total;
}

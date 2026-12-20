namespace Cotidiano_5
{
    public partial class frm_cot : Form
    {
        public frm_cot()
        {
            InitializeComponent();
        }
        private void label1_Click(object sender, EventArgs e)
        {
        }

        private void Txt_Cant_TextChanged(object sender, EventArgs e)
        {
        }
        private void TXT_discount_TextChanged(object sender, EventArgs e)
        {
        }
        private void btn_calculo_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(Txt_Cant.Text))
            {
                MessageBox.Show("Ingrese una cantidad", "❌ Validación ❌");
                Txt_Cant.Text = string.Empty;
            }

            if (!int.TryParse(Txt_Cant.Text, out int cantidad))
            {
                MessageBox.Show("Ingrese una cantidad numérica válida, no letras 😥", "✖️Error✖️");
                Txt_Cant.Text = string.Empty;
            }
            if (!int.TryParse(TXT_discount.Text, out int discount))
            {
                discount = 0; 
                MessageBox.Show("Escriba un número válido, de lo contrario se trabajará con 0%", "¿Está seguro?");
            }
            else
            {
                if (discount < 0)
                {
                    discount = 0; // Evita descuentos negativos
                }
            }

            double resultadodescuento = cantidad * (discount / 100.00);
            double resultadogeneral = cantidad - resultadodescuento;

            txtcantmostrar.Text = cantidad.ToString();
            txtdiscountmostrar.Text = resultadodescuento.ToString();
            txt_resultado.Text = resultadogeneral.ToString();
        }

        private void txtcantmostrar_TextChanged(object sender, EventArgs e)
        {
        }
        private void txtdiscountmostrar_TextChanged(object sender, EventArgs e)
        {
        }
        private void groupBox1_Enter(object sender, EventArgs e)
        {
        }
        private void txt_resultado_TextChanged(object sender, EventArgs e)
        {
        }
    }
}

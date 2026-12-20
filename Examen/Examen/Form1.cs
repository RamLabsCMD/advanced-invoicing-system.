namespace Examen
{
    public partial class FRM_examen : Form
    {
        public FRM_examen()
        {
            InitializeComponent();
        }

        private void label1_Click(object sender, EventArgs e)
        { }
        private void txt_radio_TextChanged(object sender, EventArgs e)
        {
        }
        private void btn_calcular_Click(object sender, EventArgs e)
        {
            if (string.IsNullOrEmpty(txt_radio.Text))
            {
                MessageBox.Show("Ingrese una cantidad", "❌ Validación ❌");
                txt_radio.Text = string.Empty;
                txt_radio.Focus();
            }

            if (!int.TryParse(txt_radio.Text, out int radio))
            {
                MessageBox.Show("Ingrese una cantidad numérica válida, no letras 😥", "✖️Error✖️");
                txt_radio.Text = string.Empty;
                txt_radio.Focus();
            }

            double resultado = (radio * radio) * 3.14;

            txt_result.Text = resultado.ToString();
            
        }
    }
}

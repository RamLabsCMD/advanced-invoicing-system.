namespace Practica789
{
    public partial class FRM_Start : Form
    {
        //Declaracion de Variables 
        int numero = 0;
        public FRM_Start()
        {
            InitializeComponent();
        }
        private void Form1_Load(object sender, EventArgs e)
        {

        }

        private void FRM_Start_Click(object sender, EventArgs e)
        {

        }

        private void btn_validar_Click(object sender, EventArgs e)
        {
            MessageBox.Show("Hola");
            numero = int.Parse(Txt_Numero.Text);
            //validamos si es positivo
            if (numero > 0)
            {
                //validamos si es par
                if (numero % 2 == 0)
                {
                    MessageBox.Show("El numero es positivo y par");
                }

                else
                {
                    MessageBox.Show("El numero es positivo pero no par");
                }
            }
            else

                MessageBox.Show("El numero no cumple");
        }
        private void label1_Click(object sender, EventArgs e)
        {

        }

        private void textBox1_TextChanged(object sender, EventArgs e)
        {

        }

        private void bttn_cambio_Click(object sender, EventArgs e)
        {
            Frm_menu ventana = new Frm_menu();
            ventana.Show();
            this.Hide();
        }

        private void bttn_cambio_TextChanged(object sender, EventArgs e)
        {

        }
    }
}
//No borrar nada//
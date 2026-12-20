namespace Practica789
{
    //Declaracion de variables
    public partial class Frm_Ejercicio2 : Form
    {
        public Frm_Ejercicio2()
        {
            InitializeComponent();
        }

        private void Frm_Ejercicio2_Load(object sender, EventArgs e)
        {

        }

        private void btn_Word_Click(object sender, EventArgs e)
        {
            int contador = 0;
            string palabra = txt_palabra.Text; //Variable para que obtenga los datos del textBox
            foreach (char letra in palabra) //Ciclo para validar letra por letra, con "Char" para contar cada caracter
            {
                if (Char.IsLetter(letra))
                    contador++;
                //Es lo mismo que contador=contador+1
            }
            MessageBox.Show("La frase: " + palabra + " tiene " + contador + " letra/s");

        }

        private void button1_Click(object sender, EventArgs e)
        {

        }
        private void button1_Click_1(object sender, EventArgs e)
        {
            Frm_Calculadora ventana = new Frm_Calculadora();
            ventana.Show();
            this.Hide();
        }
    }
}
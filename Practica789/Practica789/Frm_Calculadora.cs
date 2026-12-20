using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Text;
using System.Windows.Forms;

namespace Practica789
{
    public partial class Frm_Calculadora : Form
    {
        public Frm_Calculadora()
        {
            InitializeComponent();
        }

        private void Frm_Calculadora_Load(object sender, EventArgs e)
        {

        }

        private void btn_Suma_Click(object sender, EventArgs e)
        {
            int a = int.Parse(txt_valor1.Text);
            int b = int.Parse(txt_num2.Text);
            int suma = a + b;
            txt_result.Text = suma.ToString();

        }
        private void btn_resta_Click(object sender, EventArgs e)
        {
            int a = int.Parse(txt_valor1.Text);
            int b = int.Parse(txt_num2.Text);
            int resta = a - b;
            txt_result.Text = resta.ToString();
        }

        private void btn_mult_Click(object sender, EventArgs e)
        {
            int a = int.Parse(txt_valor1.Text);
            int b = int.Parse(txt_num2.Text);
            int mult = a * b;
            txt_result.Text = mult.ToString();

        }

        private void btn_Div_Click(object sender, EventArgs e)
        {
            float a = float.Parse(txt_valor1.Text);
            float b = float.Parse(txt_num2.Text);
            float div = a / b;
            txt_result.Text = div.ToString();
        }
    }
}
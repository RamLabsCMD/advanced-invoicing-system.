namespace Practica789
{
    partial class Frm_Calculadora
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            label1 = new Label();
            label2 = new Label();
            label3 = new Label();
            label4 = new Label();
            txt_valor1 = new TextBox();
            txt_num2 = new TextBox();
            txt_result = new TextBox();
            btn_Suma = new Button();
            btn_resta = new Button();
            btn_mult = new Button();
            btn_Div = new Button();
            SuspendLayout();
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.BackColor = Color.Transparent;
            label1.Font = new Font("Segoe UI", 18F, FontStyle.Regular, GraphicsUnit.Point, 0);
            label1.ForeColor = SystemColors.Control;
            label1.Location = new Point(80, 52);
            label1.Name = "label1";
            label1.Size = new Size(87, 32);
            label1.TabIndex = 0;
            label1.Text = "Valor 1";
            // 
            // label2
            // 
            label2.AutoSize = true;
            label2.BackColor = Color.Transparent;
            label2.Font = new Font("Segoe UI", 18F, FontStyle.Regular, GraphicsUnit.Point, 0);
            label2.ForeColor = SystemColors.Control;
            label2.Location = new Point(234, 164);
            label2.Name = "label2";
            label2.Size = new Size(0, 32);
            label2.TabIndex = 1;
            // 
            // label3
            // 
            label3.AutoSize = true;
            label3.BackColor = Color.Transparent;
            label3.Font = new Font("Segoe UI", 18F, FontStyle.Regular, GraphicsUnit.Point, 0);
            label3.ForeColor = SystemColors.Control;
            label3.Location = new Point(80, 157);
            label3.Name = "label3";
            label3.Size = new Size(87, 32);
            label3.TabIndex = 2;
            label3.Text = "Valor 2";
            // 
            // label4
            // 
            label4.AutoSize = true;
            label4.BackColor = Color.Transparent;
            label4.Font = new Font("Segoe UI", 18F, FontStyle.Regular, GraphicsUnit.Point, 0);
            label4.ForeColor = SystemColors.Control;
            label4.Location = new Point(80, 254);
            label4.Name = "label4";
            label4.Size = new Size(118, 32);
            label4.TabIndex = 3;
            label4.Text = "Resultado";
            // 
            // txt_valor1
            // 
            txt_valor1.Location = new Point(192, 61);
            txt_valor1.Name = "txt_valor1";
            txt_valor1.Size = new Size(153, 23);
            txt_valor1.TabIndex = 4;
            // 
            // txt_num2
            // 
            txt_num2.Location = new Point(201, 164);
            txt_num2.Name = "txt_num2";
            txt_num2.Size = new Size(153, 23);
            txt_num2.TabIndex = 5;
            // 
            // txt_result
            // 
            txt_result.Location = new Point(201, 263);
            txt_result.Name = "txt_result";
            txt_result.ReadOnly = true;
            txt_result.Size = new Size(153, 23);
            txt_result.TabIndex = 6;
            // 
            // btn_Suma
            // 
            btn_Suma.Image = Properties.Resources.suma;
            btn_Suma.Location = new Point(407, 45);
            btn_Suma.Name = "btn_Suma";
            btn_Suma.Size = new Size(79, 56);
            btn_Suma.TabIndex = 7;
            btn_Suma.UseVisualStyleBackColor = true;
            btn_Suma.Click += btn_Suma_Click;
            // 
            // btn_resta
            // 
            btn_resta.Image = Properties.Resources.menos;
            btn_resta.Location = new Point(407, 115);
            btn_resta.Name = "btn_resta";
            btn_resta.Size = new Size(79, 56);
            btn_resta.TabIndex = 8;
            btn_resta.UseVisualStyleBackColor = true;
            btn_resta.Click += btn_resta_Click;
            // 
            // btn_mult
            // 
            btn_mult.Image = Properties.Resources.multiplicacion;
            btn_mult.Location = new Point(407, 191);
            btn_mult.Name = "btn_mult";
            btn_mult.Size = new Size(79, 56);
            btn_mult.TabIndex = 9;
            btn_mult.UseVisualStyleBackColor = true;
            btn_mult.Click += btn_mult_Click;
            // 
            // btn_Div
            // 
            btn_Div.Image = Properties.Resources.division;
            btn_Div.Location = new Point(407, 263);
            btn_Div.Name = "btn_Div";
            btn_Div.Size = new Size(79, 56);
            btn_Div.TabIndex = 10;
            btn_Div.UseVisualStyleBackColor = true;
            btn_Div.Click += btn_Div_Click;
            // 
            // Frm_Calculadora
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            BackgroundImage = Properties.Resources.godzilla_minimalism_wallpaper_thumb;
            ClientSize = new Size(554, 361);
            Controls.Add(btn_Div);
            Controls.Add(btn_mult);
            Controls.Add(btn_resta);
            Controls.Add(btn_Suma);
            Controls.Add(txt_result);
            Controls.Add(txt_num2);
            Controls.Add(txt_valor1);
            Controls.Add(label4);
            Controls.Add(label3);
            Controls.Add(label2);
            Controls.Add(label1);
            Name = "Frm_Calculadora";
            Text = "Calculadora";
            Load += Frm_Calculadora_Load;
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Label label1;
        private Label label2;
        private Label label3;
        private Label label4;
        private TextBox txt_valor1;
        private TextBox txt_num2;
        private TextBox txt_result;
        private Button btn_Suma;
        private Button btn_resta;
        private Button btn_mult;
        private Button btn_Div;
    }
}
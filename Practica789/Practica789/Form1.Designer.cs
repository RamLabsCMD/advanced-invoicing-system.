namespace Practica789
{
    partial class FRM_Start
    {
        /// <summary>
        ///  Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        ///  Clean up any resources being used.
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
        ///  Required method for Designer support - do not modify
        ///  the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            btn_validar = new Button();
            label1 = new Label();
            Txt_Numero = new TextBox();
            bttn_cambio = new TextBox();
            SuspendLayout();
            // 
            // btn_validar
            // 
            btn_validar.BackColor = Color.Gold;
            btn_validar.FlatStyle = FlatStyle.Popup;
            btn_validar.Font = new Font("Comic Sans MS", 14.25F, FontStyle.Bold | FontStyle.Italic | FontStyle.Underline, GraphicsUnit.Point, 0);
            btn_validar.ForeColor = SystemColors.Desktop;
            btn_validar.Location = new Point(198, 324);
            btn_validar.Name = "btn_validar";
            btn_validar.Size = new Size(104, 56);
            btn_validar.TabIndex = 0;
            btn_validar.Text = "Validar";
            btn_validar.UseVisualStyleBackColor = false;
            btn_validar.Click += btn_validar_Click;
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.BackColor = SystemColors.InactiveCaption;
            label1.ForeColor = Color.Black;
            label1.Location = new Point(145, 164);
            label1.Name = "label1";
            label1.Size = new Size(221, 25);
            label1.TabIndex = 1;
            label1.Text = "Ingrese un numero entero";
            label1.TextAlign = ContentAlignment.MiddleCenter;
            label1.Click += label1_Click;
            // 
            // Txt_Numero
            // 
            Txt_Numero.Location = new Point(121, 228);
            Txt_Numero.Name = "Txt_Numero";
            Txt_Numero.Size = new Size(262, 33);
            Txt_Numero.TabIndex = 2;
            Txt_Numero.TextAlign = HorizontalAlignment.Center;
            Txt_Numero.TextChanged += textBox1_TextChanged;
            // 
            // bttn_cambio
            // 
            bttn_cambio.Location = new Point(307, 494);
            bttn_cambio.Name = "bttn_cambio";
            bttn_cambio.Size = new Size(160, 33);
            bttn_cambio.TabIndex = 3;
            bttn_cambio.Text = "Siguiente ejercicio";
            bttn_cambio.Click += bttn_cambio_Click;
            bttn_cambio.TextChanged += bttn_cambio_TextChanged;
            // 
            // FRM_Start
            // 
            AutoScaleDimensions = new SizeF(10F, 25F);
            AutoScaleMode = AutoScaleMode.Font;
            BackColor = Color.DarkSalmon;
            BackgroundImage = Properties.Resources.HD_wallpaper_pokemon_baby;
            ClientSize = new Size(479, 548);
            Controls.Add(bttn_cambio);
            Controls.Add(Txt_Numero);
            Controls.Add(label1);
            Controls.Add(btn_validar);
            Font = new Font("Yu Gothic UI Light", 14.25F, FontStyle.Italic, GraphicsUnit.Point, 0);
            ForeColor = SystemColors.MenuText;
            Margin = new Padding(4, 5, 4, 5);
            Name = "FRM_Start";
            StartPosition = FormStartPosition.CenterScreen;
            Text = "Practica789";
            Load += Form1_Load;
            Click += FRM_Start_Click;
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Button btn_validar;
        private Label label1;
        private TextBox Txt_Numero;
        private Button btn_cambio;
        private TextBox bttn_cambio;
    }
}

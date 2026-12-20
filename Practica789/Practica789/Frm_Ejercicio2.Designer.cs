namespace Practica789
{
    partial class Frm_Ejercicio2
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
            txt_palabra = new TextBox();
            btn_Word = new Button();
            button1 = new Button();
            SuspendLayout();
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.BackColor = Color.Transparent;
            label1.Font = new Font("Segoe UI Black", 26.25F, FontStyle.Bold | FontStyle.Italic | FontStyle.Underline, GraphicsUnit.Point, 0);
            label1.Location = new Point(54, 79);
            label1.Name = "label1";
            label1.Size = new Size(699, 47);
            label1.TabIndex = 0;
            label1.Text = "Digite la palabra para contar sus letras";
            // 
            // txt_palabra
            // 
            txt_palabra.BackColor = SystemColors.Info;
            txt_palabra.BorderStyle = BorderStyle.FixedSingle;
            txt_palabra.Font = new Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            txt_palabra.Location = new Point(230, 212);
            txt_palabra.Name = "txt_palabra";
            txt_palabra.Size = new Size(353, 29);
            txt_palabra.TabIndex = 1;
            txt_palabra.Tag = "";
            txt_palabra.TextAlign = HorizontalAlignment.Center;
            // 
            // btn_Word
            // 
            btn_Word.BackColor = Color.IndianRed;
            btn_Word.Font = new Font("Constantia", 18F, FontStyle.Bold | FontStyle.Italic, GraphicsUnit.Point, 0);
            btn_Word.Location = new Point(230, 310);
            btn_Word.Name = "btn_Word";
            btn_Word.Size = new Size(344, 62);
            btn_Word.TabIndex = 2;
            btn_Word.Text = "Valide la cantidad de letras";
            btn_Word.UseVisualStyleBackColor = false;
            btn_Word.Click += btn_Word_Click;
            // 
            // button1
            // 
            button1.Location = new Point(679, 429);
            button1.Name = "button1";
            button1.Size = new Size(145, 82);
            button1.TabIndex = 3;
            button1.Text = "Ir al menu";
            button1.UseVisualStyleBackColor = false;
            button1.Click += button1_Click_1;
            // 
            // Frm_Ejercicio2
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            BackgroundImage = Properties.Resources.thumb_1920_964310;
            ClientSize = new Size(898, 547);
            Controls.Add(button1);
            Controls.Add(btn_Word);
            Controls.Add(txt_palabra);
            Controls.Add(label1);
            Name = "Frm_Ejercicio2";
            StartPosition = FormStartPosition.CenterScreen;
            Text = "Contador de letras";
            Load += Frm_Ejercicio2_Load;
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Label label1;
        private TextBox txt_palabra;
        private Button btn_Word;
        private Button button1;
    }
}
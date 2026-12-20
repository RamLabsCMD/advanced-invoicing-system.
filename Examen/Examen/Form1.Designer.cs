namespace Examen
{
    partial class FRM_examen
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
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(FRM_examen));
            txt_result = new TextBox();
            label1 = new Label();
            label2 = new Label();
            groupBox1 = new GroupBox();
            btn_calcular = new Button();
            txt_radio = new TextBox();
            groupBox2 = new GroupBox();
            groupBox1.SuspendLayout();
            groupBox2.SuspendLayout();
            SuspendLayout();
            // 
            // txt_result
            // 
            txt_result.Location = new Point(116, 68);
            txt_result.Name = "txt_result";
            txt_result.ReadOnly = true;
            txt_result.Size = new Size(120, 33);
            txt_result.TabIndex = 1;
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.Location = new Point(33, 48);
            label1.Name = "label1";
            label1.Size = new Size(201, 25);
            label1.TabIndex = 2;
            label1.Text = "Radio(En centimetros):";
            label1.Click += label1_Click;
            // 
            // label2
            // 
            label2.AutoSize = true;
            label2.Location = new Point(46, 71);
            label2.Name = "label2";
            label2.Size = new Size(64, 25);
            label2.TabIndex = 3;
            label2.Text = "Area=";
            // 
            // groupBox1
            // 
            groupBox1.Controls.Add(btn_calcular);
            groupBox1.Controls.Add(txt_radio);
            groupBox1.Controls.Add(label1);
            groupBox1.Font = new Font("Segoe UI", 14.25F, FontStyle.Regular, GraphicsUnit.Point, 0);
            groupBox1.Location = new Point(100, 45);
            groupBox1.Name = "groupBox1";
            groupBox1.Size = new Size(377, 158);
            groupBox1.TabIndex = 4;
            groupBox1.TabStop = false;
            groupBox1.Text = "Ingrese los datos necesarios";
            // 
            // btn_calcular
            // 
            btn_calcular.Image = (Image)resources.GetObject("btn_calcular.Image");
            btn_calcular.ImageAlign = ContentAlignment.MiddleLeft;
            btn_calcular.Location = new Point(122, 88);
            btn_calcular.Name = "btn_calcular";
            btn_calcular.Size = new Size(147, 64);
            btn_calcular.TabIndex = 6;
            btn_calcular.Text = "Calcular";
            btn_calcular.TextAlign = ContentAlignment.MiddleRight;
            btn_calcular.UseVisualStyleBackColor = true;
            btn_calcular.Click += btn_calcular_Click;
            // 
            // txt_radio
            // 
            txt_radio.Location = new Point(240, 45);
            txt_radio.Name = "txt_radio";
            txt_radio.Size = new Size(111, 33);
            txt_radio.TabIndex = 0;
            txt_radio.TextChanged += txt_radio_TextChanged;
            // 
            // groupBox2
            // 
            groupBox2.Controls.Add(txt_result);
            groupBox2.Controls.Add(label2);
            groupBox2.Font = new Font("Segoe UI", 14.25F, FontStyle.Regular, GraphicsUnit.Point, 0);
            groupBox2.ForeColor = SystemColors.MenuHighlight;
            groupBox2.Location = new Point(164, 222);
            groupBox2.Name = "groupBox2";
            groupBox2.Size = new Size(287, 144);
            groupBox2.TabIndex = 5;
            groupBox2.TabStop = false;
            groupBox2.Text = "Resultado de área del círculo (En centimetros)";
            // 
            // FRM_examen
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            BackgroundImage = (Image)resources.GetObject("$this.BackgroundImage");
            ClientSize = new Size(638, 388);
            Controls.Add(groupBox2);
            Controls.Add(groupBox1);
            Icon = (Icon)resources.GetObject("$this.Icon");
            Name = "FRM_examen";
            StartPosition = FormStartPosition.CenterScreen;
            Text = "Area del circulo";
            groupBox1.ResumeLayout(false);
            groupBox1.PerformLayout();
            groupBox2.ResumeLayout(false);
            groupBox2.PerformLayout();
            ResumeLayout(false);
        }

        #endregion
        private TextBox txt_result;
        private Label label1;
        private Label label2;
        private GroupBox groupBox1;
        private GroupBox groupBox2;
        private Button btn_calcular;
        private TextBox txt_radio;
    }
}

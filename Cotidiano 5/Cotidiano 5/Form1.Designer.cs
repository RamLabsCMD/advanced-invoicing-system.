namespace Cotidiano_5
{
    partial class frm_cot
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
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(frm_cot));
            label1 = new Label();
            label2 = new Label();
            Txt_Cant = new TextBox();
            TXT_discount = new TextBox();
            txtcantmostrar = new TextBox();
            txtdiscountmostrar = new TextBox();
            txt_resultado = new TextBox();
            groupBox1 = new GroupBox();
            label5 = new Label();
            label4 = new Label();
            label3 = new Label();
            btn_calculo = new Button();
            groupBox1.SuspendLayout();
            SuspendLayout();
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.Font = new Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            label1.Location = new Point(59, 52);
            label1.Name = "label1";
            label1.Size = new Size(72, 21);
            label1.TabIndex = 0;
            label1.Text = "Cantidad";
            label1.Click += label1_Click;
            // 
            // label2
            // 
            label2.AutoSize = true;
            label2.Font = new Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            label2.Location = new Point(55, 87);
            label2.Name = "label2";
            label2.Size = new Size(83, 21);
            label2.TabIndex = 1;
            label2.Text = "Descuento";
            // 
            // Txt_Cant
            // 
            Txt_Cant.Font = new Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            Txt_Cant.Location = new Point(137, 52);
            Txt_Cant.Name = "Txt_Cant";
            Txt_Cant.Size = new Size(100, 29);
            Txt_Cant.TabIndex = 2;
            Txt_Cant.TextChanged += Txt_Cant_TextChanged;
            // 
            // TXT_discount
            // 
            TXT_discount.Font = new Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            TXT_discount.Location = new Point(137, 87);
            TXT_discount.Name = "TXT_discount";
            TXT_discount.Size = new Size(100, 29);
            TXT_discount.TabIndex = 3;
            TXT_discount.TextChanged += TXT_discount_TextChanged;
            // 
            // txtcantmostrar
            // 
            txtcantmostrar.Location = new Point(116, 47);
            txtcantmostrar.Name = "txtcantmostrar";
            txtcantmostrar.Size = new Size(100, 29);
            txtcantmostrar.TabIndex = 4;
            txtcantmostrar.TextChanged += txtcantmostrar_TextChanged;
            // 
            // txtdiscountmostrar
            // 
            txtdiscountmostrar.Location = new Point(116, 90);
            txtdiscountmostrar.Name = "txtdiscountmostrar";
            txtdiscountmostrar.Size = new Size(100, 29);
            txtdiscountmostrar.TabIndex = 5;
            txtdiscountmostrar.TextChanged += txtdiscountmostrar_TextChanged;
            // 
            // txt_resultado
            // 
            txt_resultado.Location = new Point(116, 129);
            txt_resultado.Name = "txt_resultado";
            txt_resultado.Size = new Size(100, 29);
            txt_resultado.TabIndex = 6;
            txt_resultado.TextChanged += txt_resultado_TextChanged;
            // 
            // groupBox1
            // 
            groupBox1.BackgroundImage = (Image)resources.GetObject("groupBox1.BackgroundImage");
            groupBox1.Controls.Add(label5);
            groupBox1.Controls.Add(label4);
            groupBox1.Controls.Add(label3);
            groupBox1.Controls.Add(txtcantmostrar);
            groupBox1.Controls.Add(txt_resultado);
            groupBox1.Controls.Add(txtdiscountmostrar);
            groupBox1.Font = new Font("Segoe UI", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            groupBox1.ForeColor = Color.White;
            groupBox1.Location = new Point(55, 170);
            groupBox1.Name = "groupBox1";
            groupBox1.Size = new Size(244, 211);
            groupBox1.TabIndex = 7;
            groupBox1.TabStop = false;
            groupBox1.Text = "Resultados:";
            groupBox1.Enter += groupBox1_Enter;
            // 
            // label5
            // 
            label5.AutoSize = true;
            label5.ForeColor = Color.Black;
            label5.Location = new Point(24, 137);
            label5.Name = "label5";
            label5.Size = new Size(79, 21);
            label5.TabIndex = 9;
            label5.Text = "Resultado";
            // 
            // label4
            // 
            label4.AutoSize = true;
            label4.ForeColor = Color.Black;
            label4.Location = new Point(24, 90);
            label4.Name = "label4";
            label4.Size = new Size(83, 21);
            label4.TabIndex = 8;
            label4.Text = "Descuento";
            // 
            // label3
            // 
            label3.AutoSize = true;
            label3.ForeColor = Color.Black;
            label3.Location = new Point(24, 50);
            label3.Name = "label3";
            label3.Size = new Size(72, 21);
            label3.TabIndex = 7;
            label3.Text = "Cantidad";
            // 
            // btn_calculo
            // 
            btn_calculo.Font = new Font("Segoe UI", 14.25F, FontStyle.Bold, GraphicsUnit.Point, 0);
            btn_calculo.ForeColor = SystemColors.MenuHighlight;
            btn_calculo.Location = new Point(137, 125);
            btn_calculo.Name = "btn_calculo";
            btn_calculo.Size = new Size(100, 39);
            btn_calculo.TabIndex = 8;
            btn_calculo.Text = "Calcular";
            btn_calculo.UseVisualStyleBackColor = true;
            btn_calculo.Click += btn_calculo_Click;
            // 
            // frm_cot
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            BackgroundImage = (Image)resources.GetObject("$this.BackgroundImage");
            ClientSize = new Size(357, 450);
            Controls.Add(btn_calculo);
            Controls.Add(groupBox1);
            Controls.Add(TXT_discount);
            Controls.Add(Txt_Cant);
            Controls.Add(label2);
            Controls.Add(label1);
            Icon = (Icon)resources.GetObject("$this.Icon");
            Name = "frm_cot";
            StartPosition = FormStartPosition.CenterScreen;
            Text = "Calculadora de porcentajes";
            groupBox1.ResumeLayout(false);
            groupBox1.PerformLayout();
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Label label1;
        private Label label2;
        private TextBox Txt_Cant;
        private TextBox TXT_discount;
        private TextBox txtcantmostrar;
        private TextBox txtdiscountmostrar;
        private TextBox txt_resultado;
        private GroupBox groupBox1;
        private Label label5;
        private Label label4;
        private Label label3;
        private Button btn_calculo;
    }
}

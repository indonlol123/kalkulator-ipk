package id.ardan.kalkulatoripk;
import android.app.*;
import android.graphics.Color;
import android.os.Bundle;
import android.widget.*;
import java.util.*;

public class MainActivity extends Activity {
    Ui ui; EditText input; LinearLayout resultBox;
    protected void onCreate(Bundle b){super.onCreate(b);ui=new Ui(this,Color.rgb(124,58,237));
      getWindow().setStatusBarColor(ui.bg);getWindow().setNavigationBarColor(ui.bg);
      LinearLayout c=ui.column();ui.header(c,"IPK","Kalkulator IPK","Satu mata kuliah per baris");
      LinearLayout card=ui.card();card.addView(ui.label("Daftar mata kuliah"));
      input=ui.multiline("Pemrograman, 3, A\nBasis Data, 3, B+\nBahasa Inggris, 2, A-",7);ui.add(card,input,10);
      card.addView(ui.text("Format: nama, SKS, nilai huruf atau angka 0 sampai 4.",12,ui.muted,false));
      Button sample=ui.textButton("Isi contoh");sample.setOnClickListener(v->input.setText("Pemrograman, 3, A\nBasis Data, 3, B+\nBahasa Inggris, 2, A-\nStatistika, 3, B"));ui.add(card,sample,4);
      ui.add(c,card);Button go=ui.primary("Hitung IPK");go.setOnClickListener(v->calculate());ui.add(c,go,16);
      resultBox=ui.column();ui.add(c,resultBox,20);setContentView(ui.screen(c,null));}
    double grade(String s){s=s.trim().toUpperCase(Locale.US).replace(',','.');
      try{return Double.parseDouble(s);}catch(Exception ignored){}
      switch(s){case "A":return 4;case "A-":return 3.7;case "B+":return 3.3;case "B":return 3;
        case "B-":return 2.7;case "C+":return 2.3;case "C":return 2;case "C-":return 1.7;
        case "D":return 1;case "E":return 0;default:return -1;}}
    void calculate(){resultBox.removeAllViews();double points=0;int sks=0;List<String[]> rows=new ArrayList<>();
      for(String line:input.getText().toString().split("\n")){if(line.trim().isEmpty())continue;
        String[] p=line.split("[,;]");if(p.length<3){error("Baris belum lengkap: "+line);return;}
        try{int s=Integer.parseInt(p[p.length-2].trim());double g=grade(p[p.length-1]);
          if(s<=0||g<0||g>4)throw new Exception();points+=s*g;sks+=s;
          rows.add(new String[]{String.join(",",Arrays.copyOf(p,p.length-2)).trim(),s+" SKS",p[p.length-1].trim().toUpperCase()});
        }catch(Exception e){error("Periksa SKS dan nilai pada: "+line);return;}}
      if(sks==0){error("Isi minimal satu mata kuliah.");return;}
      double ipk=points/sks;String pred=ipk>=3.51?"Cum laude":ipk>=3.01?"Sangat memuaskan":ipk>=2.76?"Memuaskan":"Perlu ditingkatkan";
      ui.summary(resultBox,"IPK",String.format(new Locale("id","ID"),"%.2f",ipk),sks+" SKS · "+pred);
      ui.section(resultBox,"Rincian",null,null);
      for(String[] r:rows)ui.add(resultBox,ui.listRow(r[2],r[0],r[1],"",ui.ink),8);}
    void error(String msg){TextView t=ui.text(msg,14,ui.danger,false);resultBox.addView(t);}
}

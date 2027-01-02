# FU's mark: a green square, the letters FU, and one small ember that says how it is. Used by the light by the clock (fu_tray.ps1).
#   The square and the letters never change, so that you always find it. Only the ember does:
#   orange and breathing: well. Yellow: something small. Red, with the square red too: look at FU. Blue: resting. Large and white: an answer waits. Grey: not known yet.
Add-Type -AssemblyName System.Drawing
$FR=24
$look=@{ GREEN=@(255,166,82); AMBER=@(255,222,84); RED=@(255,255,255); CHECKING=@(176,182,186); RESTING=@(150,170,255); ANSWER=@(255,255,255) }
function New-Frame($k,$i,$n=32) {
  $u=$n/32.0; $c=$look[$k]; $beat=if($k -in 'RESTING','CHECKING'){0}else{[Math]::Sin(2*[Math]::PI*$i/$FR)}
  $bmp=New-Object Drawing.Bitmap $n,$n; $g=[Drawing.Graphics]::FromImage($bmp); $g.SmoothingMode='AntiAlias'; $g.PixelOffsetMode='HighQuality'; $g.TextRenderingHint='AntiAliasGridFit'; $g.Clear([Drawing.Color]::Transparent)
  $r=7*$u; $w=31.5*$u; $p=New-Object Drawing.Drawing2D.GraphicsPath; $p.AddArc(0,0,2*$r,2*$r,180,90); $p.AddArc($w-2*$r,0,2*$r,2*$r,270,90); $p.AddArc($w-2*$r,$w-2*$r,2*$r,2*$r,0,90); $p.AddArc(0,$w-2*$r,2*$r,2*$r,90,90); $p.CloseFigure()
  $sq=if($k -eq 'RED'){[Drawing.Color]::FromArgb(190,38,34)}else{[Drawing.Color]::FromArgb(28,122,84)}; $g.FillPath((New-Object Drawing.SolidBrush $sq),$p)
  # the letters are drawn as shapes, so that they look the same with any font, and stay clear when Windows makes them small
  $b=New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(255,250,240)); $x=4.3*$u; $y=6.4*$u; $h=18*$u; $t=4.3*$u
  $g.FillRectangle($b,$x,$y,$t,$h); $g.FillRectangle($b,$x,$y,9.6*$u,$t); $g.FillRectangle($b,$x,($y+6.9*$u),8.4*$u,$t)
  $x2=16.2*$u; $pen=New-Object Drawing.Pen ([Drawing.Color]::FromArgb(255,250,240)),$t; $q=New-Object Drawing.Drawing2D.GraphicsPath; $q.AddLine(($x2+$t/2),$y,($x2+$t/2),($y+11.5*$u)); $q.AddArc(($x2+$t/2),($y+7.2*$u),6.3*$u,8.6*$u,180,-180); $q.AddLine(($x2+$t/2+6.3*$u),($y+11.5*$u),($x2+$t/2+6.3*$u),$y); $g.DrawPath($pen,$q)
  $d=if($k -eq 'ANSWER'){11.6+0.8*$beat}else{8.6+0.9*$beat}; $d*=$u; $cx=$(if($k -eq 'ANSWER'){24.4}else{25.6})*$u; $cy=$cx; $ring=New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(24,20,18)); $e=2.4*$u
  $g.FillEllipse($ring,($cx-($d+$e)/2),($cy-($d+$e)/2),($d+$e),($d+$e)); $g.FillEllipse((New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb($c[0],$c[1],$c[2]))),($cx-$d/2),($cy-$d/2),$d,$d)
  if($k -eq 'RED'){ $rb=New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(190,38,34)); $g.FillRectangle($rb,($cx-1.1*$u),($cy-3.4*$u),2.2*$u,4.2*$u); $g.FillEllipse($rb,($cx-1.2*$u),($cy+1.5*$u),2.4*$u,2.4*$u) }
  $g.Dispose(); $bmp }
function Save-Sheet($file) { $keys='GREEN','ANSWER','RESTING','AMBER','RED','CHECKING'; $sz=16,20,24,32,64; $all=New-Object Drawing.Bitmap 1180,360; $g=[Drawing.Graphics]::FromImage($all); $g.InterpolationMode='HighQualityBicubic'; $g.Clear([Drawing.Color]::FromArgb(26,36,38)); $g.FillRectangle([Drawing.Brushes]::WhiteSmoke,0,180,1180,180); $x=10
  foreach($k in $keys){ $o=$x; foreach($s in $sz){ $f=New-Frame $k 6; foreach($y in 20,200){ $g.DrawImage($f,(New-Object Drawing.Rectangle $o,$y,$s,$s)); if($s -eq 20){ $g.InterpolationMode='NearestNeighbor'; $sm=New-Object Drawing.Bitmap $f,20,20; $g.DrawImage($sm,(New-Object Drawing.Rectangle $x,($y+72),80,80)); $g.InterpolationMode='HighQualityBicubic' } }; $o+=$s+6 }; $x+=196 }; $all.Save($file) }

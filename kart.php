<?php
/* Talep karti: yukleme ve gosterim. Kartta telefon ve e-posta yoktur. Kartlar 30 gun sonra acilmaz ve silinir. */
declare(strict_types=1);
const GUN = 30; const EN_BUYUK = 1500000; const SAATLIK = 30; const TAVAN = 4000;
$dizin = __DIR__ . '/kartlar';
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');

function bitir(int $kod, array $v): void {
    http_response_code($kod);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    echo json_encode($v); exit;
}
function taze(string $f): bool { return is_file($f) && filemtime($f) > time() - GUN * 86400; }

if (($_SERVER['REQUEST_METHOD'] ?? '') === 'POST') {
    $ev = strtolower((string)($_SERVER['HTTP_HOST'] ?? ''));
    $o = parse_url((string)($_SERVER['HTTP_ORIGIN'] ?? ''));
    $gelen = strtolower(($o['host'] ?? '') . (isset($o['port']) ? ':' . $o['port'] : ''));
    if ($ev === '' || $gelen !== $ev) bitir(403, ['hata' => 'kaynak']);

    if (!is_dir($dizin) && !mkdir($dizin, 0755)) bitir(500, ['hata' => 'dizin']);
    if (!is_file("$dizin/.htaccess")) file_put_contents("$dizin/.htaccess", "Require all denied\n");
    foreach (glob("$dizin/*.{jpg,say}", GLOB_BRACE) ?: [] as $f) { if (!taze($f)) @unlink($f); }
    if (count(glob("$dizin/*.jpg") ?: []) >= TAVAN * 2) bitir(429, ['hata' => 'dolu']);

    $say = "$dizin/" . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('YmdH')) . '.say';
    $n = is_file($say) ? (int)file_get_contents($say) : 0;
    if ($n >= SAATLIK) bitir(429, ['hata' => 'sinir']);
    file_put_contents($say, (string)($n + 1), LOCK_EX);

    $veri = [];
    foreach (['kart' => [1080, 6000], 'on' => [1200, 630]] as $ad => [$en, $boy]) {
        $d = $_FILES[$ad] ?? null;
        if (!$d || $d['error'] !== UPLOAD_ERR_OK || $d['size'] > EN_BUYUK || !is_uploaded_file($d['tmp_name'])) bitir(400, ['hata' => 'dosya']);
        $b = @getimagesize($d['tmp_name']);
        if (!$b || $b[2] !== IMAGETYPE_JPEG || $b[0] > $en || $b[1] > $boy) bitir(400, ['hata' => 'resim']);
        $veri[$ad] = $d['tmp_name'];
    }
    $k = bin2hex(random_bytes(12));
    foreach ($veri as $ad => $gecici) {
        $hedef = "$dizin/$k" . ($ad === 'on' ? '-o' : '') . '.jpg';
        /* yeniden kodlanir: dosyada resimden baska bir sey kalmaz */
        if (function_exists('imagecreatefromjpeg')) {
            $g = @imagecreatefromjpeg($gecici);
            if (!$g || !imagejpeg($g, $hedef, 90)) bitir(400, ['hata' => 'resim']);
        } elseif (!move_uploaded_file($gecici, $hedef)) bitir(500, ['hata' => 'yaz']);
    }
    $ref = preg_match('/^MD-\d{4}-\d{3}$/', (string)($_POST['ref'] ?? '')) ? $_POST['ref'] : '';
    if ($ref !== '') file_put_contents("$dizin/$k.say", $ref);
    $yerel = preg_match('/^(127\.0\.0\.1|localhost)(:\d+)?$/', $ev);
    bitir(200, ['url' => ($yerel ? 'http://' : 'https://') . $ev . '/kart.php?k=' . $k]);
}

$k = (string)($_GET['k'] ?? '');
if (!preg_match('/^[a-f0-9]{24}$/', $k) || !taze("$dizin/$k.jpg")) {
    http_response_code(404);
    header('Content-Type: text/html; charset=utf-8');
    echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Medussa Tattoo</title><p style="font:600 16px system-ui;text-align:center;margin-top:20vh">404 · Medussa Tattoo</p>';
    exit;
}
if (isset($_GET['r'])) {
    $f = "$dizin/$k" . (isset($_GET['o']) ? '-o' : '') . '.jpg';
    header('Content-Type: image/jpeg');
    header('Cache-Control: private, max-age=86400');
    header('Content-Length: ' . filesize($f));
    readfile($f); exit;
}
$ref = is_file("$dizin/$k.say") ? trim((string)file_get_contents("$dizin/$k.say")) : '';
$baslik = htmlspecialchars('Medussa Tattoo' . ($ref !== '' ? " · $ref" : ''), ENT_QUOTES);
$ev = htmlspecialchars((string)($_SERVER['HTTP_HOST'] ?? 'medussatattoo.com'), ENT_QUOTES);
$kok = (preg_match('/^(127\.0\.0\.1|localhost)/', $ev) ? 'http://' : 'https://') . $ev . '/kart.php?k=' . $k;
header('Content-Type: text/html; charset=utf-8');
header('Cache-Control: no-store');
?><!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title><?= $baslik ?></title>
<meta property="og:title" content="<?= $baslik ?>">
<meta property="og:description" content="Request Card">
<meta property="og:image" content="<?= $kok ?>&amp;r=1&amp;o=1">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="<?= $kok ?>">
<meta property="og:type" content="website">
<style>body{margin:0;background:#FAF8FD;padding:16px;font-family:system-ui,sans-serif}
img{display:block;width:100%;max-width:540px;height:auto;margin:0 auto;border:1px solid #D3C8E8;border-radius:16px;box-shadow:0 8px 20px rgba(31,27,46,.12);background:#fff}</style>
</head><body><img src="kart.php?k=<?= $k ?>&amp;r=1" alt="<?= $baslik ?>"></body></html>

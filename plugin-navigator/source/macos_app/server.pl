#!/usr/bin/perl
# Plugin Navigator — minimal read-only HTTP server for the macOS launcher.
#
# It serves the self-contained HTML bundle on 127.0.0.1.  A real http:// origin
# is what makes localStorage persistent in Safari/Chrome; file:// pages are not
# reliable for that.  The server binds only to loopback and stays alive while
# the application window is in use (24 h idle timeout).

use strict;
use warnings;
use IO::Socket::INET;
use IO::Select;

$SIG{PIPE} = 'IGNORE';

my ($root, $state) = @ARGV;
die "usage: server.pl <resources-dir> <state-dir>\n"
  unless defined $root && defined $state;
$root =~ s{/+$}{};
$state =~ s{/+$}{};

my %types = (
  html  => 'text/html; charset=utf-8',
  htm   => 'text/html; charset=utf-8',
  js    => 'text/javascript; charset=utf-8',
  mjs   => 'text/javascript; charset=utf-8',
  css   => 'text/css; charset=utf-8',
  json  => 'application/json; charset=utf-8',
  txt   => 'text/plain; charset=utf-8',
  md    => 'text/plain; charset=utf-8',
  png   => 'image/png',
  jpg   => 'image/jpeg',
  jpeg  => 'image/jpeg',
  gif   => 'image/gif',
  svg   => 'image/svg+xml',
  ico   => 'image/x-icon',
  icns  => 'image/icns',
  wasm  => 'application/wasm',
  woff  => 'font/woff',
  woff2 => 'font/woff2',
  ttf   => 'font/ttf',
  map   => 'application/json',
);

# Try the port used last time first: the browser origin (and therefore
# localStorage) must stay stable across launches.
my @candidates;
my $port_file = "$state/mac-server.port";
my $pid_file  = "$state/mac-server.pid";
if (open my $old, '<', $port_file) {
  my $previous = <$old>;
  close $old;
  chomp $previous if defined $previous;
  push @candidates, $previous if defined $previous && $previous =~ /^\d+$/;
}
push @candidates, 47831 .. 47890;
my %seen;
@candidates = grep { !$seen{$_}++ } @candidates;

my ($listen, $port);
for my $candidate (@candidates) {
  $listen = IO::Socket::INET->new(
    LocalAddr => '127.0.0.1',
    LocalPort => $candidate,
    Proto     => 'tcp',
    Listen    => 64,
    ReuseAddr => 1,
  );
  if ($listen) {
    $port = $candidate;
    last;
  }
}
die "cannot bind to 127.0.0.1:47831-47890\n" unless $listen;
$listen->autoflush(1);

write_state($port_file, "$port\n");
write_state($pid_file, "$$\n");

$SIG{TERM} = sub { cleanup(); exit 0; };
$SIG{INT}  = sub { cleanup(); exit 0; };

print "Plugin Navigator macOS server: http://127.0.0.1:$port/\n";

my $select = IO::Select->new($listen);
while (1) {
  my @ready = $select->can_read(86400);
  last unless @ready;
  my $client = $listen->accept();
  next unless $client;
  eval { handle_request($client); 1 } or print STDERR "request error: $@\n";
  close $client;
}

cleanup();
exit 0;

sub write_state {
  my ($name, $text) = @_;
  open my $fh, '>', $name or return;
  print $fh $text;
  close $fh;
}

sub cleanup {
  if (open my $fh, '<', $pid_file) {
    my $pid = <$fh>;
    close $fh;
    chomp $pid if defined $pid;
    unlink $pid_file if defined $pid && $pid eq $$;
  }
  if (open my $fh, '<', $port_file) {
    my $saved = <$fh>;
    close $fh;
    chomp $saved if defined $saved;
    unlink $port_file if defined $saved && $saved eq $port;
  }
}

sub handle_request {
  my ($client) = @_;
  $client->autoflush(1);

  my $request = <$client>;
  return unless defined $request;
  $request =~ s/\r?\n$//;
  my ($method, $target) = split /\s+/, $request;
  return unless defined $method && defined $target;

  # Consume request headers.  The app needs no request bodies.
  while (my $line = <$client>) {
    last if $line =~ /^\r?\n$/;
  }

  my $path = $target;
  $path =~ s/[?#].*$//;
  $path =~ s/%([0-9A-Fa-f]{2})/chr(hex($1))/ge;

  if ($path eq '/__pn_ping') {
    send_body($client, 200, 'OK', 'text/plain; charset=utf-8',
              'plugin-navigator-mac');
    return;
  }

  if ($path !~ m{^/} || $path =~ /\.\./ || $path =~ /\0/) {
    send_body($client, 403, 'Forbidden', 'text/plain; charset=utf-8', "Forbidden\n");
    return;
  }

  $path =~ s{^/+}{};
  my $file = $path eq '' ? "$root/index.html" : "$root/$path";
  $file .= '/index.html' if -d $file;

  if (!-f $file || !-r $file) {
    send_body($client, 404, 'Not Found', 'text/plain; charset=utf-8', "Not Found\n");
    return;
  }

  my $size = -s $file;
  my ($extension) = $file =~ /\.([A-Za-z0-9]+)$/;
  my $type = $types{lc($extension || '')} || 'application/octet-stream';

  print $client "HTTP/1.1 200 OK\r\n";
  print $client "Content-Type: $type\r\n";
  print $client "Content-Length: $size\r\n";
  print $client "Cache-Control: no-cache\r\n";
  print $client "Connection: close\r\n";
  print $client "X-Content-Type-Options: nosniff\r\n\r\n";
  return if uc($method) eq 'HEAD';

  open my $fh, '<:raw', $file or return;
  binmode $client;
  while (read($fh, my $buffer, 65536)) {
    print $client $buffer;
  }
  close $fh;
}

sub send_body {
  my ($client, $code, $reason, $type, $body) = @_;
  my $length = length($body);
  print $client "HTTP/1.1 $code $reason\r\n";
  print $client "Content-Type: $type\r\n";
  print $client "Content-Length: $length\r\n";
  print $client "Cache-Control: no-cache\r\n";
  print $client "Connection: close\r\n";
  print $client "X-Content-Type-Options: nosniff\r\n\r\n";
  print $client $body;
}

<?php
add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style( 'magazin-fonts', 'https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap', [], null );
	wp_enqueue_style( 'magazin', get_stylesheet_uri() );
} );

add_action( 'wp_head', function () {
	?>
	<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});
	var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;
	j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);
	})(window,document,'script','dataLayer','GTM-ABC1234');</script>
	<script>
	!function(f,b,e,v,n,t,s){n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
	t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)
	}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
	fbq('init', '123456789012345');
	fbq('track', 'PageView');
	</script>
	<?php
} );

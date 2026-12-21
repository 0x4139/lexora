<?php get_header(); ?>
<main>
	<?php while ( have_posts() ) : the_post(); the_content(); endwhile; ?>
	<?php comments_template(); ?>
</main>
<?php get_footer(); ?>

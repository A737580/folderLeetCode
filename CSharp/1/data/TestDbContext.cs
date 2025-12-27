using Microsoft.EntityFrameworkCore;

public class TestDbContext : DbContext
{

    public TestDbContext(DbContextOptions<TestDbContext> options)
        : base(options)
    {
    }


    public DbSet<Employee> employees { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.Entity<Employee>(entity =>
            {
                entity.Property(ts => ts.Name)
                .IsRequired().HasMaxLength(255);

                entity.Property(ts => ts.Dec).HasColumnType("decimal(18,4)");

            }
        );

    }
}
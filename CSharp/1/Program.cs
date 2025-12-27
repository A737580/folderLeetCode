var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddNothingService();

var app = builder.Build();

app.Use(async (context, next) =>
{
    context.Response.Cookies.Append("role", "admin");

    var i = context.RequestServices.GetService<ITestService>();

    i.Nothing();

    Console.WriteLine("В куки роль админа");
    await next.Invoke();
});


app.MapControllers();

app.UseTestExtension();


app.Run();

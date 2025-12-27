

public static class TestMiddlewareExtension
{

    public static IApplicationBuilder UseTestExtension(this IApplicationBuilder builder)
    {
        return builder.UseMiddleware<TestMiddleware>();
    }

}


public static class ServieProvideExtension
{

    public static IServiceCollection AddNothingService(this IServiceCollection services)
    {

        return services.AddTransient<ITestService, TestService>();
    }

}